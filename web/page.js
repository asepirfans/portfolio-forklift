// Words, stops and project details. The world and the forklift live in stage.js.
import { PROJECTS, JOBS, SKILLS } from './data.js'
export const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
const P = (slug, name, full, text, fact, live) => ({ slug, name, full, text, fact, live, photo: PROJECTS.find(p => p.slug === slug).photos[0]?.[0] })
export const JOBS13 = [
  P('automated-escape-detection-ocr', 'Screen reader', 'OCR inspection for LCD screens', 'One camera checks that every remote control leaves the factory showing “INITIAL SETTING”, four units at a time.', ['0–1', 'defects slip through now. It used to be several a week.']),
  P('aiml-quality-inspection-ng-detection', 'Defect hunter', 'Defect detection on circuit boards', 'A vision model checks every board. When it finds a bad one, the PLC holds the pick-and-place machine.', ['96.4%', 'mAP@0.5 on the production test dataset']),
  P('autonomous-mobile-archive-cabinet-robot', 'Moving archive', 'Mobile archive cabinet robot', 'Type in a binder number and the cabinets drive themselves open, steered by a PLC and a Raspberry Pi.', ['< 45 s', 'to find a document that used to take over ten minutes']),
  P('industrial-iot-machine-telemetry-pipeline', 'Machine telemetry', 'Machine telemetry pipeline', 'ESP32 boards and PLCs report what each machine is doing, live. Before this, it went on a paper log.', ['99.8%', 'data collection uptime across shifts']),
  P('iot-water-quality', 'Water check', 'I-SANSUS water quality monitor', 'An ESP32 reads the water and a Flutter app says how clean it is, wherever you are.', ['4', 'readings from one device: temperature, pH, turbidity and TDS']),
  P('iot-plant-disease-monitoring-detection', 'Plant doctor', 'Tomato disease early warning', 'My thesis: a sensor station that watches the plants, and an app that recognises a sick leaf.', ['92.8%', 'accuracy across five leaf conditions']),
  P('factory-digitalization-suite', 'Paperless factory', 'Factory digitalization suite', 'Incoming inspection, line output and overtime moved from paper to one set of web and desktop tools.', ['3', 'departments now run fully paperless']),
  P('system-overtime-management', 'Overtime engine', 'Overtime management system', 'It works out shifts, hours and breaks for hundreds of operators, then collects the approvals.', ['< 5 s', 'for a daily report that used to take one to two hours']),
  P('qc-inspection-system', 'Final inspection', 'QC inspection system', 'Scan the box, scan the product, finish the checklist, then two people sign the lot.', ['2', 'sign-offs on every lot, each with a name and a time']),
  P('cloud-microservices-scalable-rest-api', 'Cloud backend', 'Cloud microservices', 'The backend of our Bangkit Academy capstone, on Google Cloud Run. Every push ships itself.', ['Top 50', 'capstone project, and a Distinction graduate']),
  P('cloudio', 'Cloudio', 'Cloudio, a music web app', 'Pick a song or a mood and it fills the queue by itself, with lyrics that follow along.', ['20', 'songs queued from a single mood'], ['Listen on Cloudio', 'https://cloudio-music.vercel.app/']),
  P('website-tracking-progres-gym', 'GymBro', 'GymBro, a workout tracker', 'Exercises, sets, reps and weights in one place, so the numbers show whether training is working.', null, ['Open GymBro', 'https://gym-bro-strong.vercel.app/']),
  P('celengan-genz', 'Celengan GenZ', 'Celengan GenZ, personal finance', 'Transactions, budgets, savings goals, split bills and an emergency fund in one dashboard.', null, ['Open Celengan GenZ', 'https://celengan-gen-z.vercel.app/']),
]
// The road. x is where the forklift stops, in the world of blender/world.py.
export const STOPS = [
  { id: 'start', x: -63.5, name: 'Start', text: 'I program PLCs, train vision AI, wire up IoT and build web apps. Scroll and I will drive you from my home town to the factory floor.' },
  { id: 'garut', x: -53.5, name: 'Garut', text: "Garut, West Java: tea, volcanoes, and the place I still call home. I like taking repetitive work off people's hands." },
  { id: 'polman', x: -38, name: 'Polman', text: 'Politeknik Manufaktur Bandung. B.Eng in automation engineering, cum laude with a 3.62. That greenhouse is my thesis: it spots sick tomato plants.' },
  { id: 'bangkit', x: -17, name: 'Bangkit', text: 'Bangkit Academy, 2023. Cloud computing with Google, Tokopedia, Gojek and Traveloka. Distinction graduate, top 50 capstone nationwide.', record: true },
  { id: 'samudra', x: 2, name: 'Samudra', text: 'PT Samudra Teknologi Pertiwi, 2024. As a freelancer I made these archive cabinets drive themselves, from the wiring to the web API.', record: true },
  { id: 'samjin', x: 22, name: 'Samjin', text: 'PT Samjin Indonesia, since October 2024. Vision inspection, factory software, machine data and PLC programs that keep the line moving.', record: true },
  { id: 'award', x: 39, name: 'Best Employee', text: 'Best Employee 2025 for digitalization and automation, out of more than 300 people. The cup is a little smaller in real life.' },
  { id: 'toolbox', x: 54, name: 'Toolbox', text: 'What I ship with. I prefer straightforward systems over clever complexity, so everything here has earned its container.', record: true },
  { id: 'contact', x: 68, name: 'Contact', links: true, text: 'End of the road. Open to engineering collaborations, automation projects and technical roles.' },
]
export const END = STOPS.length - 1
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => `&#${c.charCodeAt()};`), short = s => s.replace(/\s*\(.*\)$/, ''), $ = q => document.querySelector(q)
const out = (label, url, c = '') => `<a class="cta ${c}" href="${esc(url)}" target="_blank" rel="noopener">${label}</a>`
const LINKS = [['asepirfans.9c@gmail.com', 'mailto:asepirfans.9c@gmail.com'], ['WhatsApp +62 821-2816-5732', 'https://wa.me/6282128165732'], ['LinkedIn', 'https://linkedin.com/in/asepirfans'], ['GitHub', 'https://github.com/asepirfans'], ['CV', 'https://asepirfans.web.id/cv']]
$('#stops').innerHTML = STOPS.map((s, i) => `<button type="button" data-stop="${i}" aria-label="${s.name}"><span>${s.name}</span></button>`).join('')
const cap = $('#cap'), dots = [...document.querySelectorAll('#stops button')], body = document.body, touch = matchMedia('(pointer: coarse)').matches, slim = innerWidth < 820; if (slim) $('#drive').textContent = 'Drive'
let stage = null, mode = 'road', kept = 0, line = ''
// one line of text at the bottom, never more
export function say(key, html) { if (key === line) return; line = key; cap.classList.remove('on'); clearTimeout(say.t); if (html) say.t = setTimeout(() => { cap.innerHTML = html; cap.classList.add('on') }, key ? 160 : 0) }
const words = s => `<p>${esc(s.text)}</p>${s.record ? '<button type="button" data-sheet="about">Full record</button>' : ''}${s.links ? `<ul>${LINKS.map(([a, u]) => `<li><a href="${u}"${u[0] === 'h' ? ' target="_blank" rel="noopener"' : ''}>${a}</a></li>`).join('')}</ul>` : ''}`
export const crate = i => { const j = JOBS13[i]; return `<p><b>${esc(j.full)}.</b> ${esc(j.text)}</p><button type="button" data-sheet="${i}">Open the crate</button>` }

// ---- the road follows the scroll; taking the wheel or visiting the warehouse locks it
const run = $('#run'), KM = STOPS.map(s => (s.x - STOPS[0].x) / (STOPS[END].x - STOPS[0].x)), span = () => innerHeight * 1.15 * END
export const toY = u => { const n = Math.min(END - 1, Math.floor(u)); return (KM[n] + (KM[n + 1] - KM[n]) * (u - n)) * span() }, toU = y => { const k = Math.min(1, Math.max(0, y / span())); let n = 0; while (n < END - 1 && k > KM[n + 1]) n++; return n + (k - KM[n]) / (KM[n + 1] - KM[n]) }
const measure = () => { const u = where(); run.style.height = span() + innerHeight + 'px'; if (mode === 'road') scrollTo(0, toY(u)) }
export const where = () => mode === 'road' ? toU(scrollY) : kept
export function at(u) { if (mode !== 'road') return; const n = Math.round(u), near = Math.abs(u - n) < .24; near ? say('s' + n, words(STOPS[n])) : say(''); dots.forEach((d, i) => { d.classList.toggle('done', i < u + .02); i === n ? d.setAttribute('aria-current', 'step') : d.removeAttribute('aria-current') }) }
export function go(m, stop) {
  if (mode === 'road' && m !== 'road') kept = where(); const was = mode; mode = m
  body.classList.toggle('locked', m !== 'road'); body.classList.toggle('free', m === 'free'); $('#drive').setAttribute('aria-pressed', m === 'free'); $('#drive').textContent = m === 'free' ? 'Autopilot' : slim ? 'Drive' : 'Take the wheel'; $('#work').setAttribute('aria-pressed', m === 'yard'); $('#work').textContent = m === 'yard' ? slim ? 'Road' : 'Back to the road' : 'Projects'
  if (m === 'road') { if (was !== 'road') scrollTo({ top: toY(kept), behavior: 'instant' }); if (stop != null) scrollTo({ top: toY(stop), behavior: calm ? 'instant' : 'smooth' }) }
  say(''); if (m === 'yard') yardLine(); if (m === 'free') say('free', touch ? '<p>Steer with the stick, lift with the button. Everything that looks loose is loose.</p>' : '<p><kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd> to drive, <kbd>Space</kbd> to lift, <kbd>R</kbd> to reset. Everything that looks loose is loose.</p>')
  stage?.mode(m)
}
export const yardLine = () => say('yard', `<p>Thirteen projects, one crate each. ${touch ? 'Drag to look around, tap' : 'Pick'} any crate to open it.</p><button type="button" data-list>Show as a list</button>`)
export const now = () => mode
document.addEventListener('click', e => { const b = e.target.closest('[data-stop],[data-sheet],[data-list]'); if (!b) return; const d = b.dataset; if (d.sheet) open(d.sheet); else if ('list' in d) all(); else go('road', +d.stop) })
$('#home').onclick = e => { e.preventDefault(); go('road', 0) }; $('#hire').onclick = () => go('road', END); $('#work').onclick = () => go(mode === 'yard' ? 'road' : 'yard'); $('#drive').onclick = () => { go(mode === 'free' ? 'road' : 'free'); $('#stage').focus({ preventScroll: true }) }
addEventListener('resize', measure)
addEventListener('keydown', e => { if (sheet.open || e.ctrlKey || e.metaKey || e.altKey) return
  if (/^(Key[WASD])$/.test(e.code) && mode !== 'free') go('free')
  if (mode === 'road') { const d = { PageDown: 1, ArrowDown: 1, ArrowRight: 1, PageUp: -1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); go('road', Math.max(0, Math.min(END, Math.round(where()) + d))) } } else if (e.key === 'Escape') go('road') })
export const details = i => open(i)

// ---- job sheets
const list = (a, c = '') => `<ul class="${c}">${a.map(x => `<li>${esc(x)}</li>`).join('')}</ul>`, sheet = $('#sheet'), paper = $('#paper')
const show = html => { paper.innerHTML = html; if (!sheet.open) sheet.showModal(); sheet.scrollTop = 0 }
function all() { show(`<div class="top"><h2 id="sheet-title">All work</h2><p>Thirteen projects, 2023 to 2026.</p></div><div class="in"><ul class="list">${JOBS13.map((s, i) => s.slug ? `<li><button type="button" data-sheet="${i}"><span>${esc(s.full)}</span><small>${PROJECTS.find(p => p.slug === s.slug).year}</small></button></li>` : '').join('')}</ul></div>`) }
function open(id) {
  if (id === 'about') return show(`<div class="top"><h2 id="sheet-title">Asep Irfan Setiawan</h2><p>Garut, West Java, Indonesia</p></div><div class="in"><p style="margin-top:26px;font-size:20px">I design and build reliable software systems, automation workflows, and internal tools that reduce repetitive work and turn operational problems into maintainable engineering solutions.</p>
    <h3>Experience</h3>${JOBS.map(j => `<div class="job"><h3>${esc(short(j.company))}</h3><p><b>${esc(j.role)}</b><br>${esc(j.period)}, ${esc(j.location)}</p>${list(j.points)}</div>`).join('')}
    <h3>Education</h3><p><b>Politeknik Manufaktur Bandung</b><br>B.Eng Automation Engineering, Cum Laude, 3.62<br>Thesis: Design of an IoT-Based Tomato Plant Disease Monitoring and Early Detection System with Android Application.</p>
    <h3>Certifications</h3>${list(['Certified Junior Automation Maintenance Engineer (BNSP)', 'Distinction Graduate, Bangkit Academy (Google, Gojek, Tokopedia)', 'Certified Electrical Maintenance Technician (BNSP)'])}${Object.entries(SKILLS).map(([k, v]) => `<h3>${esc(k)}</h3>${list(v, 'tags')}`).join('')}
    <h3>How I work</h3><p>I prefer straightforward systems over clever complexity. Good engineering should make a product easier to understand, operate, debug, and extend.</p></div>`)
  const p = PROJECTS.find(q => q.slug === JOBS13[id].slug), more = p.links.map(u => [u.includes('github') ? 'View code' : 'Open live site', u]); if (p.youtube) more.unshift(['Watch video', 'https://youtu.be/' + p.youtube])
  show(`<div class="top"><h2 id="sheet-title">${esc(p.title)}</h2><p>${esc(p.role)}, ${esc(p.year)}</p>${more.length ? `<div class="acts">${more.map(m => out(...m)).join('')}</div>` : ''}</div><div class="in">
    ${p.photos.length ? `<div class="shots" tabindex="0" role="region" aria-label="Pictures">${p.photos.map(([f, a]) => `<figure><img src="media/${f}" alt="${esc(a)}" loading="lazy">${/, picture \d+$/.test(a) ? '' : `<figcaption>${esc(a)}</figcaption>`}</figure>`).join('')}</div>` : ''}
    ${p.result ? `<h3>Result</h3><ul class="won"><li>${esc(p.result)}</li></ul>` : ''}<h3>Overview</h3>${p.overview.map(x => `<p>${esc(x)}</p>`).join('')}
    ${p.video ? `<h3>See it run</h3><video controls preload="none" playsinline poster="media/${p.slug}.jpg" src="media/${p.slug}.mp4"></video>` : ''}${p.outcome.length ? `<h3>Outcome</h3>${list(p.outcome)}` : ''}${p.flow ? `<h3>How it works</h3><pre tabindex="0">${esc(p.flow)}</pre>` : ''}
    ${p.details.length ? `<h3>Details</h3>${list(p.details)}` : ''}<h3>Built with</h3>${list(p.tech, 'tags')}${p.lesson ? `<h3>What I learned</h3><p>${esc(p.lesson)}</p>` : ''}</div>`)
}
$('#close').onclick = () => sheet.close(); sheet.onclick = e => { if (e.target === sheet) sheet.close() }; sheet.addEventListener('close', () => { paper.innerHTML = '' })




import('./stage.js').then(m => m.start(p => { $('#load i').style.transform = `scaleX(${p})` })).then(s => { stage = s; history.scrollRestoration = 'manual'; measure(); scrollTo(0, 0); $('#load').classList.add('done'); const h = STOPS.findIndex(q => '#' + q.id === location.hash); if (location.hash === '#projects') go('yard'); else if (h > 0) go('road', h) }).catch(err => { console.error(err); $('#load').classList.add('done'); say('x', words(STOPS[END])); all() })   // no WebGL: the list and the contact line still work
