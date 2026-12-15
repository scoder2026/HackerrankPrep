#!/usr/bin/env python3
"""Generate cheatsheet.html from cheatsheet.py"""
import re, os, html as H, json
from practice_problems import PROBLEMS

DIR = os.path.dirname(os.path.abspath(__file__))
INPUT  = os.path.join(DIR, 'cheatsheet.py')
OUTPUT = os.path.join(DIR, 'cheatsheet.html')

CAT_COLOR = {'python':'#89b4fa','patterns':'#fab387','sql':'#f38ba8',
             'mysql':'#f9e2af','reasoning':'#cba6f7','prompts':'#cba6f7'}
CAT_LABEL = {'python':'Python Basics','patterns':'Patterns & Algorithms',
             'sql':'MS SQL','mysql':'MS SQL vs MySQL',
             'reasoning':'Reasoning','prompts':'Prompt Engineering'}
PYTHON_BASICS = ['VARIABLES','IF / ELIF','FOR LOOPS','FUNCTIONS','LISTS',
                 'DICTIONARIES','STRINGS','TUPLES','WHILE TRUE','SLIDING WINDOW','LIST()']

def get_cat(chapter, title):
    cu, tu = chapter.upper(), title.upper()
    if 'VS MYSQL' in cu or 'KEY DIFFERENCES' in cu: return 'mysql'
    if 'MS SQL' in cu: return 'sql'
    if 'REASONING' in cu: return 'reasoning'
    if 'PROMPT' in cu: return 'prompts'
    if any(b in tu for b in PYTHON_BASICS): return 'python'
    return 'patterns'

def make_id(title):
    return re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')

def parse(path):
    lines = open(path).read().split('\n')
    sections, chapter, i = [], 'Python', 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if re.match(r'^# ={10,}$', ln):
            i += 1
            while i < len(lines) and not re.match(r'^# ={10,}$', lines[i].rstrip()):
                t = lines[i].strip()
                if t.startswith('# '): chapter = t[2:].strip()
                i += 1
            i += 1; continue
        if re.match(r'^# -{10,}$', ln):
            i += 1; title = ''
            while i < len(lines) and not re.match(r'^# -{10,}$', lines[i].rstrip()):
                t = lines[i].strip()
                if t.startswith('# '): title = t[2:].strip()
                i += 1
            i += 1
            body = []
            while i < len(lines) and not re.match(r'^# [-=]{10,}$', lines[i].rstrip()):
                body.append(lines[i]); i += 1
            if title:
                cat = get_cat(chapter, title)
                sections.append({'title':title,'body':'\n'.join(body).rstrip(),
                                  'cat':cat,'id':make_id(title)})
            continue
        i += 1
    return sections

def process_body(body, cat):
    if cat in ('sql','mysql'):
        out = []
        for l in body.split('\n'):
            if l.startswith('# '): out.append(l[2:])
            elif l.rstrip() == '#': out.append('')
            else: out.append(l)
        return '\n'.join(out).strip()
    return body.strip()

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{display:flex;font-family:system-ui,sans-serif;background:#1e1e2e;color:#cdd6f4;min-height:100vh}
#sidebar{width:240px;min-width:240px;background:#181825;position:fixed;top:0;left:0;bottom:0;overflow-y:auto;padding:12px 8px;border-right:1px solid #313244;z-index:10}
#main{margin-left:240px;padding:24px 32px;flex:1;max-width:960px}
#search{width:100%;padding:7px 10px;background:#24273a;border:1px solid #313244;color:#cdd6f4;border-radius:6px;margin-bottom:10px;font-size:13px}
#search:focus{outline:none;border-color:#585b70}
.toc-group{margin-bottom:10px}
.toc-label{font-size:10px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;padding:3px 8px 2px;display:block}
a.toc-link{display:block;padding:3px 8px 3px 14px;font-size:12px;color:#a6adc8;text-decoration:none;border-radius:4px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
a.toc-link:hover,a.toc-link.active{background:#313244;color:#cdd6f4}
.section{margin-bottom:14px;border-radius:8px;border:1px solid #313244;overflow:hidden}
.sec-hdr{display:flex;align-items:center;gap:9px;padding:11px 15px;background:#24273a;cursor:pointer;user-select:none}
.sec-hdr:hover{background:#2a2d3e}
.sec-title{font-size:14px;font-weight:600;color:#e6e0f8;flex:1}
.tag{font-size:10px;font-weight:700;padding:2px 7px;border-radius:10px;background:rgba(255,255,255,.08);white-space:nowrap}
.arrow{font-size:11px;color:#585b70;transition:transform .18s}
.collapsed .arrow{transform:rotate(-90deg)}
.sec-body{padding:14px 16px;background:#1e1e2e}
.collapsed .sec-body{display:none}
.cw{position:relative;margin-bottom:10px}
pre{background:#11111b;padding:13px 14px;border-radius:6px;overflow-x:auto;font-size:13px;line-height:1.6;font-family:'SF Mono','Fira Code',Consolas,monospace;white-space:pre}
.cp{position:absolute;top:7px;right:7px;background:#313244;color:#cdd6f4;border:none;padding:3px 9px;border-radius:4px;font-size:11px;cursor:pointer}
.cp:hover{background:#45475a}
.ctrl{display:flex;gap:8px;margin-bottom:16px}
.cbtn{background:#313244;color:#cdd6f4;border:none;padding:5px 13px;border-radius:5px;cursor:pointer;font-size:12px}
.cbtn:hover{background:#45475a}
.hidden{display:none!important}
h1{font-size:18px;font-weight:700;color:#e6e0f8;margin-bottom:20px;padding-bottom:10px;border-bottom:1px solid #313244}
"""

PRACTICE_CSS = """
.prac-bar{background:#1e1e2e;padding:6px 16px;border-top:1px solid #313244}
.prac-btn{background:#313244;color:#cdd6f4;border:none;padding:5px 12px;border-radius:5px;cursor:pointer;font-size:12px;margin-right:6px}
.prac-btn:hover{background:#45475a}
.prac-btn.run{background:#1e6b3c;color:#a6e3a1}
.prac-btn.run:hover{background:#25854a}
.practice-panel{border-top:1px solid #313244;background:#181825;padding:16px}
.practice-panel.hidden{display:none}
.prob-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px}
.prob-num{font-size:12px;color:#6c7086}
.prob-q{font-size:14px;color:#cdd6f4;margin-bottom:12px;line-height:1.5}
.code-area{width:100%;min-height:110px;background:#11111b;color:#cdd6f4;border:1px solid #313244;border-radius:6px;padding:12px;font-family:'SF Mono','Fira Code',Consolas,monospace;font-size:13px;line-height:1.6;resize:vertical}
.code-area:focus{outline:none;border-color:#585b70}
.prac-actions{display:flex;align-items:center;margin:10px 0 8px;flex-wrap:wrap;gap:6px}
.prac-output{font-family:monospace;font-size:13px;padding:10px 12px;border-radius:6px;white-space:pre-wrap;display:none;margin-top:8px}
.prac-output.correct{background:#1e3a2a;color:#a6e3a1;border:1px solid #2d5a3d}
.prac-output.wrong{background:#3a1e1e;color:#f38ba8;border:1px solid #5a2d2d}
.prac-output.error{background:#3a2a1e;color:#fab387;border:1px solid #5a3d2d}
.prac-hint{font-size:13px;color:#f9e2af;background:#2a2510;border:1px solid #4a3d10;border-radius:6px;padding:8px 12px;margin-top:6px;display:none}
.mc-options{display:flex;flex-direction:column;gap:6px;margin-bottom:12px}
.mc-opt{background:#24273a;border:1px solid #313244;color:#cdd6f4;padding:9px 14px;border-radius:6px;cursor:pointer;text-align:left;font-size:13px}
.mc-opt:hover{background:#2a2d3e;border-color:#585b70}
.mc-opt.correct{background:#1e3a2a;border-color:#2d5a3d;color:#a6e3a1}
.mc-opt.wrong{background:#3a1e1e;border-color:#5a2d2d;color:#f38ba8}
.prac-loading{color:#6c7086;font-size:13px;padding:8px 0}
"""

JS = """
function toggle(hdr){
  var s=hdr.closest('.section');
  s.classList.toggle('collapsed');
  var c=JSON.parse(localStorage.getItem('cs')||'{}');
  c[s.id]=s.classList.contains('collapsed');
  localStorage.setItem('cs',JSON.stringify(c));
}
function cp(btn){
  var t=btn.nextElementSibling.querySelector('code').innerText;
  navigator.clipboard.writeText(t).then(function(){
    btn.textContent='Copied!';
    setTimeout(function(){btn.textContent='Copy'},1500);
  });
}
document.addEventListener('DOMContentLoaded',function(){
  var c=JSON.parse(localStorage.getItem('cs')||'{}');
  document.querySelectorAll('.section').forEach(function(s){
    if(c[s.id])s.classList.add('collapsed');
  });
});
document.getElementById('search').addEventListener('input',function(){
  var q=this.value.toLowerCase().trim();
  document.querySelectorAll('.section').forEach(function(s){
    if(!q){s.classList.remove('hidden');return;}
    var title=s.querySelector('.sec-title').textContent.toLowerCase();
    var code=s.querySelector('pre')?s.querySelector('pre').textContent.toLowerCase():'';
    s.classList.toggle('hidden',!title.includes(q)&&!code.includes(q));
  });
  document.querySelectorAll('.toc-group').forEach(function(g){
    var links=g.querySelectorAll('.toc-link');
    var any=[].some.call(links,function(l){
      var t=document.getElementById(l.getAttribute('href').slice(1));
      return t&&!t.classList.contains('hidden');
    });
    g.style.display=(any||!q)?'':'none';
  });
});
function collapseAll(){
  document.querySelectorAll('.section').forEach(function(s){s.classList.add('collapsed')});
  saveAll(true);
}
function expandAll(){
  document.querySelectorAll('.section').forEach(function(s){s.classList.remove('collapsed')});
  saveAll(false);
}
function saveAll(v){
  var c={};
  document.querySelectorAll('.section').forEach(function(s){c[s.id]=v});
  localStorage.setItem('cs',JSON.stringify(c));
}
window.addEventListener('scroll',function(){
  var cur='';
  document.querySelectorAll('.section:not(.hidden)').forEach(function(s){
    if(s.getBoundingClientRect().top<=80)cur=s.id;
  });
  document.querySelectorAll('.toc-link').forEach(function(l){
    l.classList.toggle('active',l.getAttribute('href')==='#'+cur);
  });
});

// ── PRACTICE MODE ────────────────────────────────────────────
var _pyodide=null, _pyodideLoading=false, _pyodideCallbacks=[];
function getPyodide(cb){
  if(_pyodide){cb(_pyodide);return;}
  _pyodideCallbacks.push(cb);
  if(_pyodideLoading)return;
  _pyodideLoading=true;
  var s=document.createElement('script');
  s.src='https://cdn.jsdelivr.net/pyodide/v0.25.1/full/pyodide.js';
  s.onload=function(){
    loadPyodide({indexURL:'https://cdn.jsdelivr.net/pyodide/v0.25.1/full/'}).then(function(py){
      _pyodide=py;
      _pyodideCallbacks.forEach(function(fn){fn(py)});
      _pyodideCallbacks=[];
    });
  };
  document.head.appendChild(s);
}

var _pracState={};
function openPractice(id,btn){
  var panel=document.getElementById('pp-'+id);
  if(panel.classList.contains('hidden')){
    panel.classList.remove('hidden');
    btn.textContent='Close Practice';
    if(!_pracState[id])_pracState[id]={idx:0};
    loadProblem(id);
  } else {
    panel.classList.add('hidden');
    btn.textContent='Practice';
  }
}
function loadProblem(id){
  if(!PROBLEMS[id]||!PROBLEMS[id].length)return;
  var state=_pracState[id];
  var probs=PROBLEMS[id];
  var p=probs[state.idx];
  var panel=document.getElementById('pp-'+id);
  panel.querySelector('.prob-num').textContent='Problem '+(state.idx+1)+' of '+probs.length;
  panel.querySelector('.prob-q').textContent=p.q;
  panel.querySelector('.prac-hint').style.display='none';
  panel.querySelector('.prac-hint').textContent='';
  var out=panel.querySelector('.prac-output');
  out.style.display='none'; out.textContent=''; out.className='prac-output';
  if(p.type==='code'){
    var codeWrap=panel.querySelector('.code-wrap');
    var mcWrap=panel.querySelector('.mc-wrap');
    codeWrap.style.display=''; mcWrap.style.display='none';
    panel.querySelector('.code-area').value=p.starter||'';
  } else {
    var codeWrap=panel.querySelector('.code-wrap');
    var mcWrap=panel.querySelector('.mc-wrap');
    codeWrap.style.display='none'; mcWrap.style.display='';
    var opts=mcWrap.querySelector('.mc-options');
    opts.innerHTML='';
    p.options.forEach(function(opt,i){
      var btn=document.createElement('button');
      btn.className='mc-opt'; btn.textContent=opt;
      btn.onclick=function(){checkMC(id,i)};
      opts.appendChild(btn);
    });
  }
}
function checkMC(id,chosen){
  var p=PROBLEMS[id][_pracState[id].idx];
  var panel=document.getElementById('pp-'+id);
  var btns=panel.querySelectorAll('.mc-opt');
  btns.forEach(function(b,i){
    b.onclick=null;
    if(i===p.correct)b.classList.add('correct');
    else if(i===chosen&&chosen!==p.correct)b.classList.add('wrong');
  });
  var out=panel.querySelector('.prac-output');
  out.style.display='block';
  if(chosen===p.correct){
    out.className='prac-output correct';
    out.textContent='Correct! '+p.explanation;
  } else {
    out.className='prac-output wrong';
    out.textContent='Not quite. '+p.explanation;
  }
}
function runCode(id){
  var panel=document.getElementById('pp-'+id);
  var code=panel.querySelector('.code-area').value;
  var out=panel.querySelector('.prac-output');
  out.style.display='block'; out.className='prac-output';
  out.textContent='Loading Python runtime...';
  getPyodide(function(py){
    try{
      py.runPython('import sys,io\\nsys.stdout=io.StringIO()');
      py.runPython(code);
      var result=py.runPython('sys.stdout.getvalue()').trim();
      var expected=(PROBLEMS[id]&&PROBLEMS[id][_pracState[id].idx].expected)||'';
      if(result===expected){
        out.className='prac-output correct';
        out.textContent='Correct! Your output: '+result;
      } else {
        out.className='prac-output wrong';
        out.textContent='Not quite. Your output: '+(result||'(nothing)')+' | Expected: '+expected;
      }
    } catch(e){
      out.className='prac-output error';
      out.textContent='Error: '+e.message;
    }
  });
}
function showHint(id){
  var panel=document.getElementById('pp-'+id);
  var p=PROBLEMS[id][_pracState[id].idx];
  var h=panel.querySelector('.prac-hint');
  h.textContent='Hint: '+p.hint;
  h.style.display='block';
}
function nextProblem(id){
  var probs=PROBLEMS[id]||[];
  _pracState[id].idx=(_pracState[id].idx+1)%probs.length;
  loadProblem(id);
}
"""

def render_section(s):
    cat = s['cat']
    color = CAT_COLOR[cat]
    label = CAT_LABEL[cat]
    body = process_body(s['body'], cat)
    escaped = H.escape(body)
    sid = s['id']
    has_practice = sid in PROBLEMS
    prac_btn = ''  # rendered separately below header
    prac_panel = ''
    if has_practice:
        prac_panel = (
            f'<div class="practice-panel hidden" id="pp-{sid}">'
            f'<div class="prob-header"><span class="prob-num"></span>'
            f'<div><button class="prac-btn" onclick="nextProblem(\'{sid}\')">Next →</button></div></div>'
            f'<div class="prob-q"></div>'
            f'<div class="code-wrap"><textarea class="code-area" spellcheck="false"></textarea></div>'
            f'<div class="mc-wrap" style="display:none"><div class="mc-options"></div></div>'
            f'<div class="prac-actions">'
            f'<button class="prac-btn run" onclick="runCode(\'{sid}\')">▶ Run</button>'
            f'<button class="prac-btn" onclick="showHint(\'{sid}\')">Hint</button>'
            f'</div>'
            f'<div class="prac-output"></div>'
            f'<div class="prac-hint"></div>'
            f'</div>'
        )
    prac_bar = (
        f'<div class="prac-bar">'
        f'<button class="prac-btn" onclick="openPractice(\'{sid}\',this)">&#9654; Practice</button>'
        f'</div>'
    ) if has_practice else ''
    return (
        f'<div class="section" id="{sid}">\n'
        f'<div class="sec-hdr" onclick="toggle(this)">'
        f'<span class="tag" style="color:{color}">{label}</span>'
        f'<span class="sec-title">{H.escape(s["title"])}</span>'
        f'<span class="arrow">&#9660;</span></div>\n'
        f'{prac_bar}'
        f'<div class="sec-body"><div class="cw">'
        f'<button class="cp" onclick="cp(this)">Copy</button>'
        f'<pre><code>{escaped}</code></pre>'
        f'</div></div>'
        f'{prac_panel}'
        f'</div>\n'
    )

def render_toc(sections):
    groups = {}
    for s in sections:
        groups.setdefault(s['cat'], []).append(s)
    order = ['python','patterns','sql','mysql','reasoning','prompts']
    out = []
    for cat in order:
        if cat not in groups: continue
        color = CAT_COLOR[cat]
        label = CAT_LABEL[cat]
        out.append(f'<div class="toc-group">')
        out.append(f'<span class="toc-label" style="color:{color}">{label}</span>')
        for s in groups[cat]:
            out.append(f'<a class="toc-link" href="#{s["id"]}">{H.escape(s["title"])}</a>')
        out.append('</div>')
    return '\n'.join(out)

def build(sections):
    toc = render_toc(sections)
    body_html = ''.join(render_section(s) for s in sections)
    problems_json = json.dumps(PROBLEMS, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HackerRank Cheat Sheet</title>
<style>{CSS}{PRACTICE_CSS}</style>
</head>
<body>
<nav id="sidebar">
  <input id="search" type="text" placeholder="Search sections...">
  {toc}
</nav>
<main id="main">
  <h1>HackerRank Cheat Sheet</h1>
  <div class="ctrl">
    <button class="cbtn" onclick="collapseAll()">Collapse All</button>
    <button class="cbtn" onclick="expandAll()">Expand All</button>
  </div>
  {body_html}
</main>
<script>const PROBLEMS={problems_json};\n{JS}</script>
</body></html>"""

if __name__ == '__main__':
    sections = parse(INPUT)
    html_out = build(sections)
    with open(OUTPUT, 'w') as f:
        f.write(html_out)
    print(f"Written {len(sections)} sections to {OUTPUT}")
