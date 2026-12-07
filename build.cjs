const fs = require('node:fs');
const path = require('node:path');
const root = __dirname;
let html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const baseCss = fs.readFileSync(path.join(root, 'css/base.css'), 'utf8');
html = html.replace('<link rel="stylesheet" href="css/base.css?v=20261127-3">', `<style>\n${baseCss}\n</style>`);
for (const name of ['professional.css', 'mobile-review.css', 'figma-refresh.css']) {
  const link = new RegExp(`<link rel="stylesheet" href="css/${name}(?:\\?[^\\\"]*)?">`);
  const css = fs.readFileSync(path.join(root, 'css', name), 'utf8');
  html = html.replace(link, `<style>\n${css}\n</style>`);
}
for (const name of ['db-config.js', 'db-cloud.js', 'core.js', 'app.js', 'app-riu.js', 'app-features.js', 'professional.js', 'mobile-review.js']) {
  const tag = new RegExp(`<script\\s+src="js/${name}(?:\\?[^\\"]*)?"\\s*>\\s*</script>`);
  const js = fs.readFileSync(path.join(root, 'js', name), 'utf8');
  if (!tag.test(html)) throw new Error(`No se pudo encontrar el script ${name} en index.html`);
  html = html.replace(tag, () => `<script>\n${js}\n</script>`);
}
if (/<script\s+src="js\//.test(html)) throw new Error('El archivo autocontenido conserva scripts externos');
fs.mkdirSync(path.join(root, 'dist'), { recursive: true });
fs.writeFileSync(path.join(root, 'dist', 'sistema-pedidos.html'), html);
console.log('Generado: dist/sistema-pedidos.html');
