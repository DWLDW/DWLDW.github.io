"""Inline diagram. Three views of the same lesson."""
from html import escape


def layers(labels):
    planes = []
    for i, (top, edge, stroke, artwork) in enumerate([
        ('#105751', '#073d39', '#18706b', '''
          <g fill="none" stroke="#a0e5d5" stroke-width="3">
            <rect x="18" y="20" width="134" height="130" rx="8"/>
            <path d="M18 55H152 M85 55V170 M18 88H152 M18 121H152"/>
            <path d="M32 38h52 M99 72h34 M99 105h34 M99 137h34"/>
          </g>'''),
        ('#8cd8c4', '#4da68e', '#42a790', '''
          <g fill="none" stroke="#175b50" stroke-width="3">
            <rect x="21" y="19" width="127" height="149" rx="7"/>
            <path d="M21 50h127 M39 36h49 M72 75h57 M72 109h57 M72 142h57"/>
            <path stroke-width="5" d="m36 73 6 7 15-15 M36 107l6 7 15-15 M36 141l6 7 15-15"/>
          </g>'''),
        ('#fff', '#c9dfd9', '#79aaa2', '''
          <g fill="#156a60">
            <rect x="22" y="22" width="68" height="8" rx="4"/>
            <rect x="22" y="38" width="43" height="5" rx="2.5" fill="#a3cfc6"/>
            <path d="M22 123V96h20v27zm33 0V80h20v43zm33 0V88h20v35zm33 0V59h20v64z"/>
            <path fill="none" stroke="#42b69f" stroke-width="4" d="m25 81 39-23 32 11 42-31m-15 0h15v15"/>
            <path stroke="#a3cfc6" stroke-width="5" d="M22 139h119M22 151h75"/>
          </g>''')]):
        y = 195 - 90*i
        planes.append(f"""
        <g transform="translate(0 {y})">
          <use href="#sheet" transform="translate(0 9)" fill="{edge}" stroke="{stroke}"/>
          <use href="#sheet" fill="{top}" stroke="{stroke}"/>
          <g transform="matrix(.85 .44 -.85 .44 171 3)" stroke-linecap="round" stroke-linejoin="round">{artwork}</g>
          <path d="M271 70 l40 -22h23" stroke="#608681" fill="none" stroke-width="1.3"/>
          <circle cx="271" cy="70" r="4" stroke="#fff" fill="#168774" stroke-width="1.5"/>
          <text x="345" y="53" fill="#264846" font-size="15" font-weight="700">{escape(labels[2-i])}</text>
        </g>""")
    return f"""<svg class="layers" viewBox="0 0 490 380" role="img" aria-label="{escape(', '.join(labels))}">
    <defs>
      <path id="sheet" d="M19 81 155 10Q166 4 177 10L314 81Q325 87 314 93L177 164Q166 170 155 164L19 93Q8 87 19 81Z"/>
      <pattern id="dots" width="15" height="15" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#ceded9"/></pattern>
    </defs>
    <rect width="100%" height="100%" fill="url(#dots)"/>
    <use href="#sheet" transform="translate(0 214)" fill="#d4e5e0" opacity=".6"/>
    <path stroke="#76ab9f" stroke-dasharray="4 4" d="M15 103V281 M319 103V281 M166 174V359"/>
    {''.join(planes)}</svg>"""
