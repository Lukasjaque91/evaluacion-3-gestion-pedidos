// Persistencia opcional en Supabase para el sitio estático de GitHub Pages.
// Sin configuración, la aplicación conserva su almacenamiento local de demostración.
(function (root) {
  'use strict';

  const config = root.APP_DB_CONFIG || {};
  const requested = Boolean(config.url || config.publishableKey);
  const configured = Boolean(config.url && config.publishableKey);
  let client = null;
  let clientPromise = null;
  let signedProfile = null;
  let lastSnapshot = null;

  const clone = value => JSON.parse(JSON.stringify(value));
  const fail = error => {
    if (error) throw new Error(error.message || String(error));
  };

  async function getClient() {
    if (!requested) throw new Error('La base de datos aún no está configurada.');
    if (!configured) throw new Error('Completa la URL y la clave publicable de Supabase.');
    if (client) return client;
    if (!clientPromise) {
      clientPromise = import('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.120.0/+esm')
        .then(({ createClient }) => {
          client = createClient(config.url, config.publishableKey, {
            auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
          });
          return client;
        })
        .catch(error => {
          clientPromise = null;
          throw new Error('No se pudo cargar la conexión con Supabase: ' + error.message);
        });
    }
    return clientPromise;
  }

  async function profileFor(authUser) {
    const supabase = await getClient();
    const { data, error } = await supabase
      .from('profiles')
      .select('id, username, display_name, role')
      .eq('id', authUser.id)
      .maybeSingle();
    fail(error);
    if (!data) throw new Error('La cuenta inició sesión, pero aún no tiene un perfil habilitado.');
    if (!['admin', 'user'].includes(data.role)) throw new Error('El perfil tiene un rol no válido.');
    return data;
  }

  async function loadData() {
    const supabase = await getClient();
    const [productsResult, ordersResult, profilesResult] = await Promise.all([
      supabase.from('products').select('id, name, qty, price, enabled').order('id'),
      supabase.from('orders').select('id, owner_id, created_at, status, vb, destination, processed_at, total, customer_name, customer_run, customer_phone, customer_email, customer_address, order_items(id, product_id, product_name, quantity, unit_price)').order('id'),
      supabase.from('profiles').select('id, username')
    ]);
    fail(productsResult.error);
    fail(ordersResult.error);
    fail(profilesResult.error);

    const names = new Map((profilesResult.data || []).map(profile => [profile.id, profile.username]));
    const products = (productsResult.data || []).map(product => ({
      id: Number(product.id), name: product.name, qty: Number(product.qty),
      price: Number(product.price), enabled: Boolean(product.enabled)
    }));
    const orders = (ordersResult.data || []).map(order => ({
      id: Number(order.id), owner: names.get(order.owner_id) || 'usuario',
      date: order.created_at, status: order.status, vb: order.vb,
      destination: order.destination, processed: order.processed_at,
      total: Number(order.total),
      customer: {
        name: order.customer_name, run: order.customer_run,
        phone: order.customer_phone, email: order.customer_email,
        address: order.customer_address
      },
      items: (order.order_items || []).map(item => ({
        productId: Number(item.product_id), name: item.product_name,
        qty: Number(item.quantity), price: Number(item.unit_price)
      })).sort((a, b) => a.productId - b.productId)
    }));
    return {
      products, orders,
      nextProduct: Math.max(108, ...products.map(product => product.id + 1)),
      nextOrder: Math.max(1001, ...orders.map(order => order.id + 1))
    };
  }

  async function activate(authUser) {
    const profile = await profileFor(authUser);
    const data = await loadData();
    signedProfile = profile;
    lastSnapshot = clone(data);
    return {
      profile,
      data,
      user: { username: profile.username, name: profile.display_name, role: profile.role, email: authUser.email }
    };
  }

  async function signIn(email, password) {
    const supabase = await getClient();
    const { data, error } = await supabase.auth.signInWithPassword({ email, password });
    fail(error);
    try {
      return await activate(data.user);
    } catch (activationError) {
      await supabase.auth.signOut();
      throw activationError;
    }
  }

  async function signUp(email, password) {
    const supabase = await getClient();
    const { data, error } = await supabase.auth.signUp({
      email,
      password,
      options: {
        emailRedirectTo: 'https://lukasjaque91.github.io/evaluacion-3-gestion-pedidos/',
        data: { username: email.split('@')[0], display_name: email.split('@')[0] }
      }
    });
    fail(error);
    if (!data.session) return { confirmationRequired: true };
    return { confirmationRequired: false, ...(await activate(data.user)) };
  }

  async function restore() {
    if (!requested) return null;
    const supabase = await getClient();
    const { data, error } = await supabase.auth.getSession();
    fail(error);
    if (!data.session) return null;
    try {
      return await activate(data.session.user);
    } catch (activationError) {
      await supabase.auth.signOut();
      throw activationError;
    }
  }

  async function signOut() {
    if (client && signedProfile) {
      const { error } = await client.auth.signOut();
      fail(error);
    }
    signedProfile = null;
    lastSnapshot = null;
  }

  function orderPayload(order) {
    return JSON.stringify({
      customer: order.customer,
      items: (order.items || []).map(item => ({ productId: Number(item.productId), qty: Number(item.qty) }))
        .sort((a, b) => a.productId - b.productId)
    });
  }

  async function callRpc(name, args) {
    const supabase = await getClient();
    const { data, error } = await supabase.rpc(name, args);
    fail(error);
    return data;
  }

  async function persist(currentData) {
    if (!signedProfile) throw new Error('Inicia sesión en la base de datos antes de guardar.');
    if (!lastSnapshot) throw new Error('No se cargaron los datos actuales de la base. Vuelve a iniciar sesión.');

    const before = lastSnapshot;
    const beforeOrders = new Map(before.orders.map(order => [Number(order.id), order]));
    const currentOrders = new Map(currentData.orders.map(order => [Number(order.id), order]));
    const idMap = new Map();
    const stockHandled = new Set();

    // Borrar pedidos primero libera sus líneas históricas antes de intentar borrar productos.
    for (const oldOrder of before.orders) {
      if (!currentOrders.has(Number(oldOrder.id))) {
        await callRpc('delete_order', { p_order_id: Number(oldOrder.id) });
      }
    }

    for (const order of currentData.orders) {
      const localId = Number(order.id);
      const oldOrder = beforeOrders.get(localId);
      const isNew = !oldOrder;
      let remoteId = localId;
      if (isNew || orderPayload(oldOrder) !== orderPayload(order)) {
        const result = await callRpc('save_order', {
          p_order_id: isNew ? null : localId,
          p_customer: order.customer,
          p_items: order.items.map(item => ({ product_id: Number(item.productId), quantity: Number(item.qty) }))
        });
        if (isNew) {
          remoteId = Number(result);
          idMap.set(localId, remoteId);
        }
      }

      const statusChanged = isNew ? order.status !== 'Ingresado' : oldOrder.status !== order.status;
      if (statusChanged) {
        remoteId = idMap.get(localId) || remoteId;
        await callRpc('process_order', {
          p_order_id: remoteId,
          p_vb: order.vb,
          p_destination: order.destination
        });
        if (order.status === 'Aprobado' && order.vb === 'Sí') {
          for (const item of order.items) stockHandled.add(Number(item.productId));
        }
      }
    }

    const beforeProducts = new Map(before.products.map(product => [Number(product.id), product]));
    const currentProducts = new Map(currentData.products.map(product => [Number(product.id), product]));
    for (const product of currentData.products) {
      const id = Number(product.id);
      const oldProduct = beforeProducts.get(id);
      if ((!oldProduct || JSON.stringify(oldProduct) !== JSON.stringify(product)) && !stockHandled.has(id)) {
        await callRpc('save_product', {
          p_product_id: oldProduct ? id : null,
          p_name: product.name,
          p_qty: Number(product.qty),
          p_price: Number(product.price),
          p_enabled: Boolean(product.enabled)
        });
      }
    }
    for (const oldProduct of before.products) {
      if (!currentProducts.has(Number(oldProduct.id))) {
        await callRpc('delete_product', { p_product_id: Number(oldProduct.id) });
      }
    }

    const refreshed = await loadData();
    lastSnapshot = clone(refreshed);
    return refreshed;
  }

  async function refreshIfChanged(currentData) {
    if (!signedProfile) return null;
    const refreshed = await loadData();
    const changed = JSON.stringify(refreshed) !== JSON.stringify(currentData);
    lastSnapshot = clone(refreshed);
    return changed ? refreshed : null;
  }

  function remember(data) {
    lastSnapshot = clone(data);
  }

  root.DBCloud = Object.freeze({
    isConfigured: () => requested,
    isAuthenticated: () => Boolean(signedProfile),
    signIn, signUp, signOut, restore, loadData, persist, refreshIfChanged, remember
  });
})(window);
