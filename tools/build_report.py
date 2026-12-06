from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION, WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '01 Informe'
OUT.mkdir(parents=True, exist_ok=True)
DOCX = OUT / 'Informe Evaluacion 3.docx'
MOCKUPS = Path(r'C:\Users\lukas\OneDrive\Documents\ChatGPT\Trabajo UI\Entrega Evaluacion 2\03 Mockups')
GREEN = '155B43'
DARK = '18332A'
MID = '63746C'
PALE = 'EAF3EE'
PALE2 = 'F5F8F6'
BORDER = 'D5DED9'
WHITE = 'FFFFFF'

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
sec.top_margin = Inches(.68)
sec.bottom_margin = Inches(.62)
sec.left_margin = Inches(.72)
sec.right_margin = Inches(.72)

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Aptos'
normal.font.size = Pt(9)
normal.font.color.rgb = RGBColor.from_string(DARK)
normal.paragraph_format.space_after = Pt(4)
normal.paragraph_format.line_spacing = 1.04
for name, size in [('Title', 25), ('Heading 1', 16), ('Heading 2', 11.5), ('Heading 3', 9.5)]:
    st = styles[name]
    st.font.name = 'Aptos Display' if name in ('Title', 'Heading 1') else 'Aptos'
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(DARK)
    st.paragraph_format.space_before = Pt(7 if name != 'Title' else 0)
    st.paragraph_format.space_after = Pt(4)
    st.paragraph_format.keep_with_next = True
    if name == 'Title' and st._element.pPr is not None:
        border = st._element.pPr.find(qn('w:pBdr'))
        if border is not None:
            st._element.pPr.remove(border)

def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    shd = pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        pr.append(shd)
    shd.set(qn('w:fill'), fill)

def margins(cell, top=75, start=95, bottom=75, end=95):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn('w:' + m))
        if node is None:
            node = OxmlElement('w:' + m)
            tcMar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')

def borders(table):
    tblPr = table._tbl.tblPr
    b = tblPr.first_child_found_in('w:tblBorders')
    if b is None:
        b = OxmlElement('w:tblBorders')
        tblPr.append(b)
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = b.find(qn('w:' + edge))
        if el is None:
            el = OxmlElement('w:' + edge)
            b.append(el)
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), '5')
        el.set(qn('w:space'), '0')
        el.set(qn('w:color'), BORDER)

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader')
    tblHeader.set(qn('w:val'), 'true')
    trPr.append(tblHeader)

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:cantSplit'))

def set_widths(table, widths):
    table.autofit = False
    for row in table.rows:
        for i, width in enumerate(widths):
            row.cells[i].width = Inches(width)

def cell_text(cell, value, size=8, bold=False, color=DARK, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ''
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(str(value))
    run.font.name = 'Aptos'
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    margins(cell)

def table(headers, rows, widths, size=8, align_cols=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = 'Table Grid'
    borders(t)
    for i, h in enumerate(headers):
        cell_text(t.rows[0].cells[i], h, size=size, bold=True, color=WHITE,
                  align=WD_ALIGN_PARAGRAPH.CENTER if align_cols and i in align_cols else WD_ALIGN_PARAGRAPH.LEFT)
        shade(t.rows[0].cells[i], GREEN)
    set_repeat_table_header(t.rows[0])
    no_split(t.rows[0])
    for ri, values in enumerate(rows):
        cells = t.add_row().cells
        for i, value in enumerate(values):
            a = WD_ALIGN_PARAGRAPH.CENTER if align_cols and i in align_cols else WD_ALIGN_PARAGRAPH.LEFT
            cell_text(cells[i], value, size=size, align=a)
            if ri % 2 == 1:
                shade(cells[i], PALE2)
        no_split(t.rows[-1])
    set_widths(t, widths)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.line_spacing = .6
    p.add_run(' ').font.size = Pt(2)
    return t

def para(text='', style=None, bold_prefix=None, align=None, size=None, color=None, italic=False):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if bold_prefix and text.startswith(bold_prefix):
        a = p.add_run(bold_prefix)
        a.bold = True
        b = p.add_run(text[len(bold_prefix):])
        runs = [a, b]
    else:
        runs = [p.add_run(text)]
    for r in runs:
        r.font.name = 'Aptos'
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = RGBColor.from_string(color)
        if italic:
            r.italic = True
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(.18 + level*.18)
    p.paragraph_format.first_line_indent = Inches(-.12)
    r = p.add_run(text)
    r.font.name = 'Aptos'
    r.font.size = Pt(8.6)
    return p

def heading(text, level=1):
    return doc.add_heading(text, level=level)

def page_header(section):
    h = section.header.paragraphs[0]
    h.text = 'UNIVERSIDAD DE TALCA  /  INTERFACES DE USUARIO  /  EVALUACIÓN 3'
    h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for r in h.runs:
        r.font.name = 'Aptos'
        r.font.size = Pt(7)
        r.font.color.rgb = RGBColor.from_string(MID)
    f = section.footer.paragraphs[0]
    f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    f.text = 'Gestión de pedidos  ·  6 de diciembre de 2026  ·  Página '
    for r in f.runs:
        r.font.name = 'Aptos'
        r.font.size = Pt(7)
        r.font.color.rgb = RGBColor.from_string(MID)
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'PAGE')
    f._p.append(fld)

def add_landscape_section():
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    s.orientation = WD_ORIENT.LANDSCAPE
    s.page_width, s.page_height = Inches(11.69), Inches(8.27)
    s.top_margin, s.bottom_margin = Inches(.55), Inches(.52)
    s.left_margin, s.right_margin = Inches(.4), Inches(.4)
    return s

def add_portrait_section():
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    s.orientation = WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = Inches(8.27), Inches(11.69)
    s.top_margin, s.bottom_margin = Inches(.62), Inches(.58)
    s.left_margin, s.right_margin = Inches(.68), Inches(.68)
    return s

# Portada
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(22)
r = p.add_run('UNIVERSIDAD DE TALCA\nFACULTAD DE ECONOMÍA Y NEGOCIOS\nESCUELA DE INGENIERÍA INFORMÁTICA EMPRESARIAL')
r.font.name = 'Aptos'
r.font.size = Pt(10)
r.font.bold = True
r.font.color.rgb = RGBColor.from_string(GREEN)
para('', size=10)
para('EVALUACIÓN 3', align=WD_ALIGN_PARAGRAPH.CENTER, size=12, color=MID)
p = doc.add_paragraph(style='Title')
pPr = p._p.get_or_add_pPr()
title_border = pPr.find(qn('w:pBdr'))
if title_border is not None:
    pPr.remove(title_border)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(9)
p.paragraph_format.space_after = Pt(9)
p.add_run('Informe de implementación\nSistema de gestión de pedidos')
para('Construcción de interfaces HTML5, CSS3 y JavaScript para una cadena de supermercados', align=WD_ALIGN_PARAGRAPH.CENTER, size=11, color=MID)
para('', size=8)
table(['Antecedente', 'Información'], [
    ['Integrantes', 'Lukas Jaque · Jose Orellana · Fernando Fuentes · Matias Caceres'],
    ['Jefe de Grupo', 'Lukas Jaque'],
    ['Aportes individuales', 'Lukas Jaque: prototipo y gestión de GitHub. Jose Orellana y Matias Caceres: elaboración de los informes. Fernando Fuentes no participó en el desarrollo del proyecto.'],
    ['Académico', 'M. Sc. Sergio Antonio Baltierra Valenzuela'],
    ['Actividad curricular', 'Interfaces de Usuario · 2026'],
    ['Fecha límite', '6 de diciembre de 2026, 23:59 horas'],
    ['Versión local', '6 de diciembre de 2026'],
], [1.75, 5.0], size=9)
para('Estado de avance', style='Heading 2')
para('Repositorio público: https://github.com/Lukasjaque91/evaluacion-3-gestion-pedidos. Rediseño editable en Figma (siete vistas de escritorio y una móvil, con componentes y tokens): https://www.figma.com/design/GqXmLBvqp3ZEUQUMYCgF2c. La URL de GitHub aún debe comunicarse al docente. Aportes informados: Lukas Jaque realizó el prototipo y gestionó GitHub; Jose Orellana y Matias Caceres elaboraron los informes. Fernando Fuentes no participó en el desarrollo del proyecto, según lo informado por el equipo.', size=9.0)
para('El prototipo usa datos ficticios y almacenamiento del navegador. No procesa pedidos reales ni implementa seguridad de servidor.', size=8.2, color=MID, italic=True)

# Página 2: objetivo, correcciones y arquitectura
doc.add_page_break()
heading('1. Alcance y correcciones incorporadas', 1)
para('El proyecto implementa los flujos de acceso, catálogo de productos, ingreso y consulta de pedidos y procesamiento administrativo en dos pasos. La estructura conserva los perfiles admin y user de la Evaluación 2 y aplica las reglas de interfaz del RIU. La cobertura se apoya en pruebas automáticas de reglas y una revisión manual en navegador con datos ficticios.')
heading('Correcciones trabajadas desde la Evaluación 2', 2)
table(['Hallazgo / criterio', 'Cambio aplicado', 'Comprobación'], [
    ['Cantidad y valor negativos señalados durante la revisión del prototipo.', 'La cantidad admite desde cero y el precio desde un peso; ambos exigen enteros y la lógica rechaza -1 y -1000 al guardar.', '15 casos de reglas aprobados; rechazo manual en formulario.'],
    ['Stock igual a cero debe impedir seleccionar el producto.', 'El producto se deshabilita automáticamente y deja de aparecer como opción de pedido.', 'Pruebas RIU 4 y RIU 6.1.'],
    ['El procesamiento necesita V.B. y destino dependientes.', 'Enviar parte deshabilitado y se habilita al elegir V.B.; Aceptar exige ambas selecciones.', 'Revisión manual del pedido 1002.'],
    ['Productos y pedidos requieren selección única y reglas de edición/eliminación.', 'Se exige una fila, se conserva el historial de uso y se limita la gestión de pedidos al propietario.', 'Pruebas RIU 5, 6.2 y 6.3.'],
    ['Consistencia visual y uso móvil.', 'Encabezado, navegación y pie compartidos; estilos separados y reglas de diseño móvil; se añadieron tokens y componentes reutilizables en Figma.', 'Vistas escritorio/móvil revisadas; revisar la captura real en móvil antes de enviar.'],
    ['El prototipo de Evaluación 2 debía evolucionar a código mantenible.', 'HTML, CSS y JavaScript separados, más una compilación autocontenida para abrir sin instalación.', 'Construcción local de dist/sistema-pedidos.html.'],
], [2.05, 3.25, 1.45], size=7.7)
heading('Arquitectura y decisiones', 2)
table(['Capa', 'Archivos', 'Responsabilidad'], [
    ['Estructura', 'index.html', 'Puntos de montaje, navegación semántica y carga de recursos.'],
    ['Presentación', 'css/base.css, professional.css, mobile-review.css, figma-refresh.css', 'Estilo común, rediseño visual y adaptación a pantallas estrechas.'],
    ['Lógica', 'js/core.js, app.js, app-riu.js, app-features.js, professional.js', 'Reglas del dominio, vistas, validaciones, cálculos, listados y componentes.'],
    ['Distribución', 'build.cjs → dist/sistema-pedidos.html', 'Integra HTML, CSS y JavaScript en un archivo portable.'],
], [1.0, 2.55, 3.2], size=7.8)
para('Decisión técnica: la lógica común de validación y stock se concentra en core.js para evitar depender solo de atributos HTML. localStorage permite persistir datos entre visitas del mismo navegador, pero no sincroniza locales ni sustituye una base de datos. Las credenciales de demostración son admin/Admin123 y user/User123.', size=8.2)

# Páginas 3-5: matrices landscape
land = add_landscape_section()
heading('2. Matriz de trazabilidad Interfaces × RIU', 1)
para('Las filas identifican las once interfaces de la Evaluación 2 y las columnas incluyen RIU 1–10 y subrequisitos 6.1–6.3. T = cobertura funcional implementada; P = cobertura parcial por limitación local/client-side; - = la interfaz no participa directamente.', size=8.2)
interfaces = [
    ('I01','Login y estados',['T','T','','','','','','','','','','','']),
    ('I02','Dashboard admin',['T','T','T','','','','','','','','T','','P']),
    ('I03','Dashboard user',['T','T','T','','','','','','','','','T','P']),
    ('I04','Productos listado',['T','','','','','T','','','','','T','','P']),
    ('I05','Ingresar Producto',['T','','','','','T','T','','','','T','','P']),
    ('I06','Editar Producto',['T','','','','','T','','T','','','T','','P']),
    ('I07','Eliminar Producto',['T','','','','','T','','','T','','T','','P']),
    ('I08','Procesamiento Paso 1',['T','','','','','','','','','T','T','','P']),
    ('I09','Procesamiento Paso 2',['T','','','','','','','','','T','T','','P']),
    ('I10','Pedidos',['T','','','T','','','','','','','','T','P']),
    ('I11','Pedido Ingresado',['T','','','','T','','','','','','','T','P']),
]
headers = ['ID','Interfaz','R1','R2','R3','R4','R5','R6','6.1','6.2','6.3','R7','R8','R9','R10']
rows = [[iid,name,*cells] for iid,name,cells in interfaces]
widths = [.35,1.55]+[.69]*13
table(headers, rows, widths, size=7.4, align_cols=set(range(2,15)))
para('Trazabilidad funcional: el flujo Pedidos recorre I10 → I11 → I08 → I09; el catálogo recorre I04 → I05/I06/I07. R10 aparece parcial porque las restricciones viven en el cliente y no existe servidor que autorice cada operación.', size=8.1)

doc.add_page_break()
heading('2.1 Justificación por interfaz', 1)
interface_rows = [
    ['I01','Login y estados','R1, R2','Total','Comparte cabecera/pie y valida credenciales, usuario inexistente, bloqueo al tercer intento y retorno al login al cerrar sesión.'],
    ['I02','Dashboard admin','R1, R2, R3, R8, R10','Parcial en R10','Presenta el perfil admin, resumen y accesos a Productos/Procesamiento. El render limita vistas según rol en el cliente.'],
    ['I03','Dashboard user','R1, R2, R3, R9, R10','Parcial en R10','Presenta accesos a pedidos propios y consulta. El catálogo y procesamiento no forman parte de su navegación.'],
    ['I04','Productos listado','R1, R6, R8, R10','Parcial en R10','Lista, busca, filtra, ordena y permite seleccionar una fila antes de acciones de administración.'],
    ['I05','Ingresar Producto','R1, R6, R6.1, R8, R10','Parcial en R10','Número autogenerado; cantidad y valor son enteros positivos/no negativos según regla; cero fuerza deshabilitado.'],
    ['I06','Editar Producto','R1, R6, R6.2, R8, R10','Parcial en R10','Precarga datos y bloquea el valor del producto deshabilitado o asociado a pedidos.'],
    ['I07','Eliminar Producto','R1, R6, R6.3, R8, R10','Parcial en R10','Pide confirmación y protege productos que ya tienen pedidos asociados.'],
    ['I08','Procesamiento Paso 1','R1, R7, R8, R10','Parcial en R10','Filtra y selecciona un pedido ingresado; el paso siguiente exige una selección.'],
    ['I09','Procesamiento Paso 2','R1, R7, R8, R10','Parcial en R10','Muestra datos en solo lectura, depende Enviar de V.B. y activa Aceptar solo con ambas opciones.'],
    ['I10','Pedidos','R1, R4, R9, R10','Parcial en R10','Valida datos, busca desde tres caracteres, limita cantidad, calcula CLP y presenta cinco filas iniciales.'],
    ['I11','Pedido Ingresado','R1, R5, R9, R10','Parcial en R10','Lista pedidos del usuario y admite consulta, edición o eliminación mientras siguen ingresados.'],
]
table(['ID','Interfaz','RIU relacionados','Cobertura','Justificación técnica'], interface_rows,
      [.43,1.35,1.48,1.08,6.55], size=7.6)

doc.add_page_break()
heading('2.2 Cobertura y fundamento por requisito', 1)
riu_rows = [
    ['RIU 1','I01–I11','Total','Un único render construye HEAD, menú y FOOT; las vistas cambian solo el BODY.'],
    ['RIU 2','I01–I03','Total','Login alfanumérico, usuario inexistente, bloqueo tras tres intentos, dashboard y logout.'],
    ['RIU 3','I02–I03','Total','El rol define menús, métricas y tareas mostradas en cada dashboard.'],
    ['RIU 4','I10','Total','Formulario de cliente, detalle con filas, selector, búsqueda desde 3 letras, cálculo CLP y validación.'],
    ['RIU 5','I11','Total','Lista, selección única y control de propiedad/estado para editar y eliminar.'],
    ['RIU 6','I04–I07','Total','CRUD, selección única, búsqueda y reglas de stock, uso e historial.'],
    ['RIU 6.1','I05','Total','Alta con identificador, campos validados y stock cero deshabilitado.'],
    ['RIU 6.2','I06','Total','Edición precargada; precio protegido si el producto está en uso o deshabilitado.'],
    ['RIU 6.3','I07','Total','Eliminación confirmada y bloqueada si hay registros asociados.'],
    ['RIU 7','I08–I09','Total','Dos pasos, datos de lectura, dependencia de selectores y actualización de estado/stock.'],
    ['RIU 8','I02, I04–I09','Total en UI','El menú y la lista de vistas permitidas limitan la navegación al rol admin.'],
    ['RIU 9','I03, I10–I11','Total en UI','El menú y las consultas limitan la navegación y los pedidos al rol user.'],
    ['RIU 10','I02–I11','Parcial','Guardas de vista y propiedad operan en JavaScript del navegador; sin servidor no hay autorización resistente a manipulación.'],
]
table(['Requisito','Interfaces','Estado','Fundamento técnico / evidencia'], riu_rows,
      [.85,1.5,1.25,7.25], size=8.0)
para('“Total en UI” describe el comportamiento de la demostración local. No equivale a una auditoría de seguridad: los perfiles, credenciales y datos se ejecutan en el navegador.', size=8, color=MID, italic=True)

# Páginas portrait: plan, evidencia, prompts y cierre
add_portrait_section()
heading('3. Plan de pruebas ejecutado', 1)
para('Verificación compara reglas y salidas del código contra RIU. Validación manual comprueba los flujos visibles con una persona revisora; no se realizó estudio con clientes ni locales. Los casos negativos y de límite que protegen reglas críticas se ejecutaron en las pruebas automatizadas.')
test_rows = [
    ['P01','RIU 2','Positiva','Login correcto para admin/user; dashboard y opciones del perfil.','Navegación manual correcta.'],
    ['P02','RIU 2','Negativa/límite','Usuario inexistente, contraseña incorrecta y tercer intento fallido.','15 reglas aprobadas.'],
    ['P03','RIU 4','Negativa','Formulario vacío, datos de contacto mal formados y línea incompleta.','Reglas automatizadas; formulario vacío rechazado en navegador.'],
    ['P04','RIU 4','Límite','Cantidad 100 válida; 101, -1 y decimales rechazados; total CLP.','15 reglas aprobadas; cálculo manual 2 × $1.290 = $2.580.'],
    ['P05','RIU 4','Límite','Búsqueda con dos letras sin coincidencias; con tres, encuentra secuencia consecutiva.','14 reglas aprobadas; selección y cálculo manuales.'],
    ['P06','RIU 5','Positiva/negativa','Editar y eliminar pedido propio ingresado; bloquear otro propietario/estado.','Reglas de propiedad aprobadas; flujo visual parcial.'],
    ['P07','RIU 6.1','Negativa/límite','Cantidad -1, valor -1000 y cantidad cero.','15 reglas aprobadas; límites negativos cubiertos.'],
    ['P08','RIU 6.2–6.3','Negativa','Proteger precio, cambio de estado y eliminación al existir uso/historial.','Reglas automatizadas aprobadas; CRUD probado manualmente.'],
    ['P09','RIU 7','Negativa','Sin pedido seleccionado; V.B. o destino sin completar.','Selectores y Aceptar bloqueados según paso manual.'],
    ['P10','RIU 7','Positiva/límite','Sí + Producción aprueba y descuenta una vez; No rechaza sin descontar; Pendiente conserva; stock insuficiente no descuenta parcialmente.','15 reglas aprobadas; flujo de aprobación registrado en revisión previa.'],
    ['P11','Transversal','Regresión','Búsqueda sin acentos, CSV, escape de fórmulas y comprobante.','Prueba de funcionalidades aprobada.'],
    ['P12','RIU 1, 8–10','Accesibilidad y móvil','Navegar con teclado y recorrer el pedido y su procesamiento en móvil, tablet y escritorio.','Chrome: foco, etiquetas, Enter/Escape y flujo revisados; sin desbordamiento horizontal en 320–1366 px. Ver test-results/revision-movil-teclado.md.'],
    ['P13','Transversal','Usabilidad','Una persona representativa completa tareas del local; registrar dificultades sin guiar sus acciones.','Pendiente: no se realizó una prueba con participante humano.'],
]
table(['ID','RIU','Tipo','Procedimiento y resultado esperado','Resultado observado'], test_rows,
      [.42,.6,.85,3.45,1.55], size=7.2)
para('Resultado automatizado verificado el 4-12-2026: 15/15 casos de reglas, pruebas de características, transacciones de demostración y 50/50 escenarios sintéticos aprobados. Los 50 escenarios son simulaciones de código; no son 50 personas.', size=8.0)
para('Revisión manual en navegador el 4-12-2026: perfil administrador y catálogo con 15 productos; en perfil usuario, el formulario mostró los 15 productos, exigió tres letras para buscar, devolvió cuatro resultados para “tal” y calculó 2 × $1.290 = $2.580 CLP. Se ingresó el pedido ficticio 1001, se comprobó su estado y se eliminó al terminar la prueba. También se solicitó directamente #products sin sesión y después como usuario; en ambos casos el catálogo admin no se mostró. El modo oscuro se comprobó después del ajuste: cifras legibles y texto del botón principal con contraste. No se conserva ese registro de prueba.', size=8.0)
para('Recorrido funcional y revisión de teclado en Chrome el 6-12-2026: se creó un pedido por 2 × Tallarines 400 g ($2.580), se aprobó para Producción y se verificó que el stock pasara de 150 a 148. La navegación por teclado, el foco visible, Enter/Escape, las etiquetas del formulario y los anchos de 320 a 1366 px se revisaron sin errores ni desbordamiento horizontal. Fue un recorrido automatizado, no una prueba con participante humano; el detalle está en test-results/revision-movil-teclado.md.', size=8.0)

doc.add_page_break()
heading('4. Evidencia visual y de ejecución', 1)
para('Las figuras 1 y 2 son capturas de los marcos editables del rediseño Figma. Son referencias de diseño. Las figuras 3 y 4 muestran la aplicación en ejecución en Chrome, capturada el 6 de diciembre de 2026 en escritorio y móvil.')
imgrow = doc.add_table(rows=1, cols=2)
imgrow.alignment = WD_TABLE_ALIGNMENT.CENTER
imgrow.autofit = False
for idx, (filename, caption) in enumerate([
    (ROOT / 'test-results' / 'figma-ingreso-final.png','Figura 1. Rediseño Figma · ingreso de pedido en escritorio.'),
    (ROOT / 'test-results' / 'figma-movil-final.png','Figura 2. Rediseño Figma · formulario móvil.'),
]):
    cell = imgrow.rows[0].cells[idx]
    cell.width = Inches(4.65 if idx == 0 else 2.05)
    cell.text = ''
    path = filename
    if path.exists():
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Inches(4.35 if idx == 0 else 1.45))
    cp = cell.add_paragraph(caption)
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(0)
    for r in cp.runs:
        r.font.name = 'Aptos'
        r.font.size = Pt(7.3)
        r.font.italic = True
        r.font.color.rgb = RGBColor.from_string(MID)
runtime_row = doc.add_table(rows=1, cols=2)
runtime_row.alignment = WD_TABLE_ALIGNMENT.CENTER
runtime_row.autofit = False
for idx, (filename, caption) in enumerate([
    (ROOT / 'test-results' / 'captura-app-pedido-escritorio-vista.png','Figura 3. Aplicación en ejecución · ingreso de pedido en escritorio, 1366 × 900.'),
    (ROOT / 'test-results' / 'captura-app-pedido-movil-vista.png','Figura 4. Aplicación en ejecución · ingreso de pedido en móvil, 390 × 844.'),
]):
    cell = runtime_row.rows[0].cells[idx]
    cell.width = Inches(4.65 if idx == 0 else 2.05)
    cell.text = ''
    if filename.exists():
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(filename), width=Inches(4.0 if idx == 0 else 1.8))
    cp = cell.add_paragraph(caption)
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(0)
    for r in cp.runs:
        r.font.name = 'Aptos'
        r.font.size = Pt(7.3)
        r.font.italic = True
        r.font.color.rgb = RGBColor.from_string(MID)
para('Registro de pruebas: test-results/revision-manual.md y test-results/revision-movil-teclado.md. La revisión automatizada no sustituye una prueba con participante representativo.', size=8.2)
heading('Fuentes de verificación', 2)
bullet('tests/acceptance.test.cjs: validaciones de acceso, búsqueda, filas, límites, cálculos, productos, pedidos y stock.')
bullet('tests/features.test.cjs: búsqueda sin acentos, CSV seguro y comprobante de pedido.')
bullet('tests/professional.test.cjs: datos de demostración con confirmación y reversión si falla la operación.')
bullet('tests/simulated-locals.test.cjs: 50 escenarios sintéticos; no representa investigación con participantes.')

doc.add_page_break()
heading('5. Prompts e iteración con IA', 1)
para('Se utilizó Codex como asistente para analizar el RIU, proponer cambios en HTML/CSS/JavaScript, actualizar pruebas y redactar evidencia. Node.js se usó para construir el HTML autocontenido y ejecutar las pruebas. La salida generada se revisó contra el requisito y se probó antes de conservarla.')
heading('Aplicación de una estructura RECETA', 2)
table(['Elemento del encargo', 'Aplicación en este proyecto'], [
    ['Rol y contexto','Asistencia de desarrollo frontend para una interfaz académica de gestión de pedidos de supermercado, con perfiles admin y user.'],
    ['Requerimientos','RIU 1–10 y subrequisitos 6.1–6.3; accesibilidad básica, consistencia, datos de prueba ficticios y alcance local.'],
    ['Restricciones','Separar HTML/CSS/JS, no admitir cantidades/valores negativos, no simular personas reales ni declarar seguridad de servidor.'],
    ['Entrega esperada','Cambios en archivos identificables, reglas justificadas, matriz, casos positivos/negativos/de límite y resultados reproducibles.'],
    ['Revisión','Ejecutar pruebas, revisar la interfaz en navegador, corregir fallos y actualizar registro y compilación.'],
], [1.55,5.3], size=8.0)
heading('Solicitudes e iteraciones documentadas', 2)
bullet('“Quiero que hagas más funcional la página”: se integran pantallas, operaciones de pedidos/productos y persistencia local.')
bullet('“Acá no se debería poder colocar -1” y “-1000”: se refuerzan límites de cantidad y valor en controles y lógica de datos.')
bullet('“Haz como que 50 personas prueben la página”: se ejecutan 50 escenarios sintéticos; el informe aclara que no son participantes humanos.')
bullet('“Revisa que todos los botones funcionen”: se combinan pruebas automatizadas con comprobación manual de flujos clave.')
heading('Secuencia CoT registrada como pasos verificables', 2)
para('Leer RIU → relacionar requisito e interfaz → definir resultado esperado → implementar y construir → ejecutar casos positivos, negativos y de límite → comprobar el flujo en navegador → registrar el resultado y la limitación. La secuencia deja evidencia comprobable para que el equipo pueda revisar cada decisión.')

heading('6. Conclusión y tareas para cerrar la entrega', 1)
para('La versión local implementa el núcleo funcional de las once interfaces, corrige la entrada de valores negativos y cubre reglas de pedido, stock, selección y procesamiento. La mayor limitación es la arquitectura sin servidor: autenticación, permisos y datos permanecen en el navegador. R10 se marca parcial hasta que exista una capa de autorización de servidor o se justifique el alcance académico aceptado.')
table(['Pendiente antes de enviar a Educandus', 'Estado'], [
    ['Comunicar al docente la URL https://github.com/Lukasjaque91/evaluacion-3-gestion-pedidos. El repositorio público contiene el código, README, pruebas e informes. La pauta pedía enviar el enlace entre el 16 y el 20 de noviembre; consultar cómo regularizar el plazo vencido.', 'Pendiente'],
    ['Realizar una prueba con una persona representativa; el recorrido automatizado y los 50 escenarios sintéticos no sustituyen participantes humanos.', 'Pendiente'],
    ['Revisar informe, URL y código final con el grupo y entregar DOCX + PDF + repositorio dentro del plazo.', 'Pendiente'],
], [5.8,1.0], size=7.8)
para('Bibliografía: Universidad de Talca, Evaluación 3 - Interfaces de Usuario - 2026; Requerimientos Interfaz de Usuario (RIU); Evaluación 2 - Interfaces de Usuario - 2026 y prototipo del grupo.', size=7.6, color=MID)

for s in doc.sections:
    page_header(s)

doc.core_properties.title = 'Informe de implementación - Sistema de gestión de pedidos'
doc.core_properties.subject = 'Evaluación 3 - Interfaces de Usuario - 2026'
doc.core_properties.author = 'Equipo de trabajo'
doc.core_properties.keywords = 'RIU, interfaz de usuario, gestión de pedidos'
doc.save(DOCX)
print(DOCX)
