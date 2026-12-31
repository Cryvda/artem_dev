
import html as H
LOKI = open('Локи — Пантеон домашней лаборатории.html', encoding='utf-8').read()
CSS = LOKI.split('<style>')[1].split('</style>')[0]
SCRIPT = open('script.tmpl', encoding='utf-8').read()

ICONS = {
 'eye':'<circle cx="12" cy="12" r="3.4"/><path d="M2.5 12c2.6-4.4 6-6.6 9.5-6.6S20.9 7.6 21.5 12c-.6 4.4-4 6.6-7.5 6.6S5.1 16.4 2.5 12z" stroke-linecap="round"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M19.1 4.9L17 7M7 17l-2.1 2.1" stroke-linecap="round"/>',
 'clock':'<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2" stroke-linecap="round"/>',
 'cal':'<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 9.5h17M8 3v4M16 3v4M7.5 13h3M13.5 13h3M7.5 16.5h3M13.5 16.5h3" stroke-linecap="round"/>',
 'box':'<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z" stroke-linejoin="round"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9" stroke-linecap="round"/>',
 'key':'<circle cx="8" cy="14" r="3.4"/><path d="M10.6 11.4L20 2.5M16.5 6l2.5 2.5M13.5 9l2 2" stroke-linecap="round"/>',
 'door':'<rect x="6" y="3.5" width="12" height="17" rx="1.5"/><circle cx="14.5" cy="12" r="1.2"/><path d="M3 20.5h18" stroke-linecap="round"/>',
 'anvil':'<path d="M4 9h11c2 0 3-1.4 5-2v2c0 2.5-2.2 4-5 4h-4v3H7v-3H4V9z" stroke-linejoin="round"/><path d="M7 19h9" stroke-linecap="round"/>',
 'fire':'<path d="M12 3c1 3-4 5-4 10a4.5 4.5 0 0 0 9 0c0-2-1-3.4-2-4.5 0 1.8-1.2 2.5-2 2.5.6-1.6.2-5-1-8z" stroke-linejoin="round"/>',
 'wheel':'<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3"/><path d="M12 3.5v5M12 15.5v5M3.5 12h5M15.5 12h5M6 6l3.5 3.5M14.5 14.5L18 18M18 6l-3.5 3.5M9.5 14.5L6 18" stroke-linecap="round"/>',
 'wing':'<path d="M3 13c4-1 7-4 8-8 3 2 4 5 3.5 8M3 13c3 0 5 1.5 6 4M3 13c2.5-.5 4.5.5 5.5 2M3 13c1.5-1 3-1.2 4.5-1" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.5 13H21" stroke-linecap="round"/>',
 'radio':'<circle cx="12" cy="13" r="1.6"/><path d="M8.5 9.5a5 5 0 0 1 7 0M6 7a9 9 0 0 1 12 0M12 15v6" stroke-linecap="round"/>',
 'heart':'<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 3c0 5.4-7.5 10-7.5 10z" stroke-linejoin="round"/>',
 'shield':'<path d="M12 3l7 2.6v6c0 4.6-3 7.8-7 9.4-4-1.6-7-4.8-7-9.4v-6L12 3z" stroke-linejoin="round"/><path d="M9 12l2.2 2.2L15.5 10" stroke-linecap="round" stroke-linejoin="round"/>',
 'db':'<ellipse cx="12" cy="6" rx="7.5" ry="3"/><path d="M4.5 6v12c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3V6M4.5 12c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3" stroke-linecap="round"/>',
 'gear':'<circle cx="12" cy="12" r="3.2"/><path d="M12 3.5v3M12 17.5v3M4.8 7.8l2.6 1.5M16.6 14.7l2.6 1.5M4.8 16.2l2.6-1.5M16.6 9.3l2.6-1.5" stroke-linecap="round"/>',
 'temp':'<path d="M10 4a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0V4z" stroke-linejoin="round"/><circle cx="12" cy="16" r="1.6"/>',
 'relay':'<rect x="4" y="8" width="16" height="8" rx="2"/><path d="M8 8v8M16 8v8M12 4v4" stroke-linecap="round"/>',
 'gate':'<path d="M5 20V8a7 7 0 0 1 14 0v12" stroke-linecap="round"/><path d="M5 20h14M12 3.5V20M8.5 20v-8M15.5 20v-8" stroke-linecap="round"/>',
 'ssh':'<rect x="3" y="4.5" width="18" height="15" rx="2"/><path d="M7 9.5l3 2.5-3 2.5M12.5 15h4" stroke-linecap="round" stroke-linejoin="round"/>',
 'code':'<path d="M9 7l-5 5 5 5M15 7l5 5-5 5" stroke-linecap="round" stroke-linejoin="round"/>',
 'tag':'<path d="M4 12l8-8h8v8l-8 8-8-8z" stroke-linejoin="round"/><circle cx="16" cy="8" r="1.4"/>',
 'warnic':'<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5" stroke-linecap="round"/>',
 'lock':'<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3" stroke-linecap="round"/>',
 'feather':'<path d="M4 20l6-6M6 14c4-8 10-10 14-10 0 4-2 10-10 14l-4-4z" stroke-linecap="round" stroke-linejoin="round"/>',
}

def esc(s): return H.escape(s)
def A(icon, what, why):
    return ('<li><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" stroke-width="1.6">%s</svg>'
            '<span><span class="what">%s</span> — <span class="why">%s</span></span></li>' % (ICONS[icon], what, why))
def LI(t, s):
    return '<li data-k=""><span class="box"></span><span class="t">%s<span class="s">%s</span></span></li>' % (t, s)
def CODE(lbl, body):
    return '<div class="lbl">%s</div><code class="blk">%s</code>' % (lbl, esc(body))
def WARN(b, t):
    return ('<div class="warnbox"><svg class="ic" viewBox="0 0 24 24" fill="none" stroke="var(--warn)" stroke-width="1.6">%s</svg>'
            '<span><b>%s</b> %s</span></div>' % (ICONS['warnic'], b, t))
def FNODE(b, s): return '<div class="fnode"><b>%s</b><span>%s</span></div>' % (b, s)
def FLOW(title, ph, nodes, rule):
    n = '<div class="farrow">&rarr;</div>'.join(FNODE(a,b) for a,b in nodes)
    return ('<section class="panel fade"><h2>%s</h2><p class="ph">%s</p><div class="flow">%s</div>'
            '<div class="frule">%s</div></section>') % (title, ph, n, rule)
def TBL(title, ph, head, rows):
    th = ''.join('<th>%s</th>' % h for h in head)
    tr = ''.join('<tr><td>%s</td></tr>' % '</td><td>'.join(r) for r in rows)
    return ('<section class="panel fade"><h2>%s</h2><p class="ph">%s</p><div class="tblwrap">'
            '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></section>') % (title, ph, th, tr)
def PHASE(h, p): return '<div class="phase"><h4>%s</h4><p>%s</p></div>' % (h, p)
def PHASES(title, ph, items):
    return ('<section class="panel fade"><h2>%s</h2><p class="ph">%s</p>'
            '<div class="phases">%s</div></section>') % (title, ph, ''.join(PHASE(*i) for i in items))
def CHECK(god, items):
    lis = ''.join(LI(t,s).replace('data-k=""', 'data-k="c%d"' % i) for i,(t,s) in enumerate(items,1))
    return ('<section class="panel fade"><h2>Чек-лист %s</h2><p class="ph">Каждый пункт — один виток судьбы. Отмечай кликом — страница запомнит.</p>'
            '<p class="count" id="%s-count">Закрыто: 0 из %d</p><ul class="check" id="%s-checklist">%s</ul></section>') % (
            god, god, len(items), god, lis)
def leads(ps): return '\n\n'.join('<p class="lead">%s</p>' % p for p in ps)

TPL = open('tpl.txt', encoding='utf-8').read()
def page(cfg):
    svcs = ''
    if cfg.get('service'):
        svcs = '<a class="btn btn-blue" href="%s">&rarr; Перейти к сервису</a>' % cfg['service']
    d = dict(cfg)
    d['css'] = CSS
    d['svcs'] = svcs
    d['script'] = SCRIPT % dict(url=cfg.get('url',''), god=cfg['god'], shot=cfg.get('shot','бог ещё не поднят'))
    return TPL % d
