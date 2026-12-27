const buscador = document.querySelector('#buscador')
if (buscador) {
  const campo = buscador.querySelector('input')
  const estado = document.querySelector('#estado')
  const filas = Array.from(document.querySelectorAll('#indice li'))
  const normalizar = s => s.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '')
    .replace(/\s+/g, '').replace(/dia0?(?=\d)/g, 'dia')
  const filtrar = () => {
    const consulta = normalizar(campo.value)
    let encontrados = 0
    for (const fila of filas) {
      fila.hidden = !normalizar(fila.textContent).includes(consulta)
      if (!fila.hidden) encontrados++
    }
    estado.textContent = !consulta ? '' : encontrados === 0
      ? 'Sin resultados. Prueba con otro título, día o número de proposición.'
      : encontrados === 1 ? '1 entrada' : encontrados + ' entradas'
  }
  buscador.hidden = false
  campo.addEventListener('input', filtrar)
  window.addEventListener('pageshow', filtrar)
}

const copiar = document.querySelector('#copiar')
if (copiar && navigator.clipboard) {
  copiar.hidden = false
  copiar.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(location.origin + location.pathname)
      copiar.textContent = 'Enlace copiado'
    } catch {
      copiar.textContent = 'Copia la URL del navegador'
    }
    setTimeout(() => { copiar.textContent = 'Copiar enlace' }, 2500)
  })
}
