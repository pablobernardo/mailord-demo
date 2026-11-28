// Prueba el índice generado con la misma búsqueda MiniSearch que usa VitePress.
import assert from 'node:assert/strict'
import { readFile, readdir } from 'node:fs/promises'
import { join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import MiniSearch from 'minisearch'

const docs = resolve(process.argv[2])
const chunks = join(docs, 'assets', 'chunks')
const chunkNames = await readdir(chunks)
const indexes = chunkNames.filter((name) => name.startsWith('@localSearchIndexroot.') && name.endsWith('.js'))
assert.equal(indexes.length, 1)
assert.equal(chunkNames.filter((name) => name.startsWith('VPLocalSearchBox.')).length, 1)
assert.equal(chunkNames.filter((name) => name.startsWith('VPAlgoliaSearchBox.')).length, 0)
const { default: index } = await import(pathToFileURL(join(chunks, indexes[0])).href)
const search = MiniSearch.loadJSON(index, {
  fields: ['title', 'titles', 'text'],
  storeFields: ['title', 'titles'],
  searchOptions: { fuzzy: 0.2, prefix: true, boost: { title: 4, text: 2, titles: 1 } },
})

const base = '/mailord-demo/docs/'
const url = (id) => base + id.replace(/^\//, '')
const ids = Object.values(JSON.parse(index).documentIds)
assert.equal(ids.length, search.documentCount)
assert.equal(new Set(ids.map((id) => id.split('#')[0])).size, 17)

for (const id of ids) {
  const [relative, fragment] = id.split('#')
  const file = join(docs, relative.endsWith('/') ? relative + 'index.html' : relative)
  const html = await readFile(file, 'utf8')
  assert.ok(html.includes(`id="${fragment}"`), url(id))
}

for (const [query, expected] of [
  ['evidencia local de alcance limitado', '/arquitectura.html#evidencia-local-de-alcance-limitado'],
  ['verifica la sesión y selecciona la tienda', '/user-guide/acceso-y-tiendas.html#verifica-la-sesion-y-selecciona-la-tienda'],
  ['consentimiento seguimiento verificación', '/developer-guide/consentimiento-y-verificacion.html#consentimiento-seguimiento-y-verificacion'],
  ['hitos observados', '/hitos-verificados.html#hitos-observados'],
]) {
  const results = search.search(query).slice(0, 16)
  assert.ok(results.some((result) => result.id === expected), JSON.stringify({ query, results }))
  console.log(`${query} → ${url(expected)}`)
}
assert.equal(search.search('zzzzsincoincidencia999').length, 0)
for (const page of ['index.html', 'hoja-de-ruta.html']) {
  const html = await readFile(join(docs, page), 'utf8')
  assert.match(html, /href="(?:\.\/|\/mailord-demo\/docs\/)hitos-verificados\.html"/)
}
console.log(`5 consultas; ${ids.length} anclas válidas en 17 páginas indexadas.`)
