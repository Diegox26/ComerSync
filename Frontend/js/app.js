const API = 'http://127.0.0.1:5000';

document.addEventListener('DOMContentLoaded', () => {
    checkHealth();
    loadProducts();
    loadClients();
    setupEvents();
});

function showToast(msg, type = 'success') {
    const c = document.getElementById('toast-container');
    const t = document.createElement('div');
    t.className = `toast ${type}`;
    t.innerHTML = `<i class="fa-solid ${type === 'success' ? 'fa-check' : 'fa-triangle-exclamation'}"></i><span>${msg}</span>`;
    c.appendChild(t);
    setTimeout(() => { t.style.opacity = '0'; setTimeout(() => t.remove(), 300); }, 3500);
}

async function checkHealth() {
    const badge = document.getElementById('health-indicator');
    const text = document.getElementById('health-text');
    try {
        const res = await fetch(`${API}/api/health`);
        const json = await res.json();
        if (json.exito) {
            badge.className = 'health-badge online';
            text.textContent = 'Conectado';
        } else { throw new Error(); }
    } catch {
        badge.className = 'health-badge offline';
        text.textContent = 'Desconectado';
    }
}

function setupEvents() {
    document.querySelectorAll('.nav-item').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
            btn.classList.add('active');
            const target = btn.getAttribute('data-tab');
            document.getElementById(target).classList.add('active');
            const isProd = target === 'productos-tab';
            document.getElementById('page-title').textContent = isProd ? 'Productos e Inventario' : 'Gestión de Clientes';
            document.getElementById('page-subtitle').textContent = isProd ? 'Administra el catálogo y existencias' : 'Administra clientes registrados';
            document.getElementById('btn-nuevo-text').textContent = isProd ? 'Nuevo Producto' : 'Nuevo Cliente';
        });
    });

    document.getElementById('btn-refrescar').addEventListener('click', () => {
        checkHealth(); loadProducts(); loadClients(); showToast('Datos actualizados.');
    });

    document.getElementById('btn-nuevo').addEventListener('click', () => {
        if (document.getElementById('productos-tab').classList.contains('active')) openProductModal();
        else openClientModal();
    });

    document.querySelectorAll('.modal-close, [data-modal]').forEach(el => {
        el.addEventListener('click', () => {
            document.getElementById(el.getAttribute('data-modal') || el.closest('.modal').id).classList.remove('open');
        });
    });

    document.getElementById('form-producto').addEventListener('submit', saveProduct);
    document.getElementById('form-cliente').addEventListener('submit', saveClient);

    document.getElementById('buscar-producto').addEventListener('input', (e) => {
        const q = e.target.value.toLowerCase();
        document.querySelectorAll('#tbody-productos tr').forEach(tr => {
            tr.style.display = tr.textContent.toLowerCase().includes(q) ? '' : 'none';
        });
    });

    document.getElementById('buscar-cliente').addEventListener('input', (e) => {
        const q = e.target.value.toLowerCase();
        document.querySelectorAll('#tbody-clientes tr').forEach(tr => {
            tr.style.display = tr.textContent.toLowerCase().includes(q) ? '' : 'none';
        });
    });
}

async function loadProducts() {
    try {
        const res = await fetch(`${API}/api/productos`);
        const json = await res.json();
        const tbody = document.getElementById('tbody-productos');
        tbody.innerHTML = '';
        if (!json.exito || !json.datos.length) {
            tbody.innerHTML = `<tr><td colspan="8" style="text-align:center;color:#64748b;">No hay productos.</td></tr>`;
            return;
        }
        json.datos.forEach(p => {
            const low = p.stock_actual <= p.stock_minimo;
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>#${p.id_producto}</td>
                <td><strong>${p.codigo_sku}</strong></td>
                <td>${p.nombre}</td>
                <td>$${Number(p.precio).toFixed(2)}</td>
                <td><span class="badge ${low ? 'badge-danger' : 'badge-success'}">${p.stock_actual}</span></td>
                <td>${p.stock_minimo}</td>
                <td>${p.ubicacion_bodega || 'BOD-GEN'}</td>
                <td>
                    <button class="btn btn-icon btn-edit" onclick="editProduct(${p.id_producto})"><i class="fa-solid fa-pen"></i></button>
                    <button class="btn btn-icon btn-delete" onclick="deleteProduct(${p.id_producto})"><i class="fa-solid fa-trash"></i></button>
                </td>`;
            tbody.appendChild(tr);
        });
    } catch { showToast('Error al cargar productos.', 'error'); }
}

function openProductModal(p = null) {
    const modal = document.getElementById('modal-producto');
    const form = document.getElementById('form-producto');
    form.reset();
    if (p) {
        document.getElementById('modal-producto-titulo').textContent = 'Editar Producto';
        document.getElementById('prod-id').value = p.id_producto;
        document.getElementById('prod-sku').value = p.codigo_sku;
        document.getElementById('prod-sku').disabled = true;
        document.getElementById('prod-nombre').value = p.nombre;
        document.getElementById('prod-descripcion').value = p.descripcion || '';
        document.getElementById('prod-precio').value = p.precio;
        document.getElementById('prod-stock').value = p.stock_actual;
        document.getElementById('prod-minimo').value = p.stock_minimo;
        document.getElementById('prod-bodega').value = p.ubicacion_bodega;
    } else {
        document.getElementById('modal-producto-titulo').textContent = 'Nuevo Producto';
        document.getElementById('prod-id').value = '';
        document.getElementById('prod-sku').disabled = false;
    }
    modal.classList.add('open');
}

async function saveProduct(e) {
    e.preventDefault();
    const id = document.getElementById('prod-id').value;
    const data = {
        codigo_sku: document.getElementById('prod-sku').value,
        nombre: document.getElementById('prod-nombre').value,
        descripcion: document.getElementById('prod-descripcion').value,
        precio: parseFloat(document.getElementById('prod-precio').value),
        stock_actual: parseInt(document.getElementById('prod-stock').value),
        stock_minimo: parseInt(document.getElementById('prod-minimo').value),
        ubicacion_bodega: document.getElementById('prod-bodega').value
    };
    const url = id ? `${API}/api/productos/${id}` : `${API}/api/productos`;
    try {
        const res = await fetch(url, { method: id ? 'PUT' : 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data) });
        const json = await res.json();
        if (res.ok && json.exito) {
            showToast(json.mensaje);
            document.getElementById('modal-producto').classList.remove('open');
            loadProducts();
        } else { showToast(json.mensaje || 'Error al guardar', 'error'); }
    } catch { showToast('Error de conexión', 'error'); }
}

async function editProduct(id) {
    try {
        const res = await fetch(`${API}/api/productos/${id}`);
        const json = await res.json();
        if (json.exito) openProductModal(json.datos);
        else showToast('No encontrado', 'error');
    } catch { showToast('Error', 'error'); }
}

async function deleteProduct(id) {
    if (!confirm('¿Eliminar producto?')) return;
    try {
        const res = await fetch(`${API}/api/productos/${id}`, { method: 'DELETE' });
        const json = await res.json();
        if (res.ok && json.exito) { showToast(json.mensaje); loadProducts(); }
        else showToast(json.mensaje || 'Error', 'error');
    } catch { showToast('Error', 'error'); }
}

async function loadClients() {
    try {
        const res = await fetch(`${API}/api/clientes`);
        const json = await res.json();
        const tbody = document.getElementById('tbody-clientes');
        tbody.innerHTML = '';
        if (!json.exito || !json.datos.length) {
            tbody.innerHTML = `<tr><td colspan="7" style="text-align:center;color:#64748b;">No hay clientes.</td></tr>`;
            return;
        }
        json.datos.forEach(c => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>#${c.id_cliente}</td>
                <td><strong>${c.numero_documento}</strong></td>
                <td>${c.nombre_completo}</td>
                <td>${c.correo}</td>
                <td>${c.telefono || 'N/A'}</td>
                <td>${c.ciudad}</td>
                <td>${new Date(c.fecha_registro).toLocaleDateString()}</td>`;
            tbody.appendChild(tr);
        });
    } catch { showToast('Error al cargar clientes.', 'error'); }
}

function openClientModal() {
    document.getElementById('form-cliente').reset();
    document.getElementById('modal-cliente').classList.add('open');
}

async function saveClient(e) {
    e.preventDefault();
    const data = {
        numero_documento: document.getElementById('cli-doc').value,
        nombre_completo: document.getElementById('cli-nombre').value,
        correo: document.getElementById('cli-correo').value,
        telefono: document.getElementById('cli-telefono').value,
        ciudad: document.getElementById('cli-ciudad').value
    };
    try {
        const res = await fetch(`${API}/api/clientes`, { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data) });
        const json = await res.json();
        if (res.ok && json.exito) {
            showToast(json.mensaje);
            document.getElementById('modal-cliente').classList.remove('open');
            loadClients();
        } else { showToast(json.mensaje || 'Error al registrar', 'error'); }
    } catch { showToast('Error de conexión', 'error'); }
}


