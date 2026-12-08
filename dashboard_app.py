import os
import json
import base64
import importlib
import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
import macro_basket_data

CUSTOM_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "custom_assets.json")


def get_merged_assets():
    importlib.reload(macro_basket_data)
    data = {k: v for k, v in macro_basket_data.BENCHMARK_DATA.items()}
    if os.path.exists(CUSTOM_FILE):
        with open(CUSTOM_FILE, "r", encoding="utf-8") as f:
            data.update(json.load(f))
    return data


def save_custom_asset(payload: dict):
    cur = {}
    if os.path.exists(CUSTOM_FILE):
        with open(CUSTOM_FILE, "r", encoding="utf-8") as f:
            cur = json.load(f)
    code = payload["code"].strip().upper()
    cur[code] = {
        "block": "4_CUSTOM", "name": payload["name"].strip(), "unit": payload["unit"].strip(),
        "source": payload.get("source", "User Curated").strip(), "audit": "CURATED",
        "prices_rub": {int(k): float(v) for k, v in payload["prices_rub"].items() if str(v).strip()},
    }
    with open(CUSTOM_FILE, "w", encoding="utf-8") as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
HTML_PAGE = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><title>Purchasing Power & Audit Studio</title>
<style>
body{background:#0d1117;color:#e6edf3;font-family:'Segoe UI',Arial,sans-serif;margin:0;padding:20px 28px}
.top{max-width:1360px;margin:0 auto 16px;display:flex;justify-content:space-between;align-items:center}
.full{max-width:1360px;margin:0 auto 20px}
.grid2{max-width:1360px;margin:auto;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.card{background:#161b22;border:1px solid #30363d;border-radius:12px;padding:20px}
h1{font-size:24px;margin:0} h2{font-size:18px;color:#58a6ff;margin:0 0 14px}
select,input,textarea,button{background:#0d1117;color:#e6edf3;border:1px solid #30363d;border-radius:8px;padding:9px 12px;font-size:14px}
button{background:#238636;border-color:#2ea043;font-weight:600;cursor:pointer} button:hover{background:#2ea043}
button.sec{background:#1f6feb;border-color:#388bfd}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
.picks{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:14px}
canvas{width:100%;height:500px;background:#0d1117;border:1px solid #21262d;border-radius:10px;display:block}
.res{background:#0d1117;padding:14px;border-radius:8px;border-left:4px solid #3fb950;font-size:15px;line-height:1.6}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
</style></head><body>
<div class="top"><h1>📊 Purchasing Power & Fact-Audit Studio (2015–2026)</h1>
<button class="sec" onclick="exportPng()">📸 Сохранить крупный график для GitHub</button></div>
<div class="full card"><h2>1. Сравнение 6 активов и реальных вещей (График роста от базы 2015 = 100%)</h2>
<div class="picks"><select id="a1"></select><select id="a2"></select><select id="a3"></select>
<select id="a4"></select><select id="a5"></select><select id="a6"></select></div>
<div class="row"><button onclick="drawChart()">🔄 Перестроить крупный график</button>
<span style="color:#8b949e;font-size:13px">Совет: выбирай любые 6 из 20 позиций или добавь свои справа внизу</span></div>
<canvas id="cv" width="1320" height="520"></canvas></div>
<div class="grid2"><div class="card"><h2>2. Кросс-обменник (Что угодно во что угодно)</h2>
<div class="row"><input id="amt" type="number" value="100" style="width:95px"><select id="fromA"></select>
<select id="fromY"><option>2015</option><option selected>2016</option><option>2018</option><option>2020</option><option>2022</option></select>
<span>→ в</span><select id="toA"></select><span>(2026)</span><button onclick="calcSwap()">Посчитать</button></div>
<div id="swapRes" class="res">Выберите активы и нажмите «Посчитать».</div>
<h2 style="margin-top:18px">3. Галлюцинометр (проверка цифр в тексте)</h2>
<textarea id="txtIn" rows="2" style="width:96%">В 2016 году доллар стоил 67 рублей, а лопата стоила 900 рублей.</textarea>
<div class="row" style="margin-top:8px"><button onclick="runAudit()">🔍 Проверить факты</button></div><div id="audRes" class="res">Готов.</div></div>
<div class="card"><h2>4. Добавить свой товар / актив в базу (сразу попадёт в график)</h2>
<div class="row"><input id="cCode" placeholder="Код (напр. COFFEE)" style="width:45%"><input id="cUnit" placeholder="Ед. изм (чашка, кг, шт)" style="width:45%"></div>
<div class="row"><input id="cName" placeholder="Название (напр. Капучино 0.3л)" style="width:95%"></div>
<div class="grid4" id="yrInputs"></div><div class="row" style="margin-top:12px"><button onclick="addAsset()">➕ Сохранить в базу и обновить списки</button></div></div></div>"""
HTML_SCRIPT = """<script>
let DB={}; const YEARS=[2015,2016,2018,2020,2022,2024,2026];
const COLS=['#3fb950','#d29922','#f85149','#58a6ff','#bc8cff','#39d353'];
async function init(){
  DB=await (await fetch('/api/assets')).json();
  const keys=Object.keys(DB);
  ['a1','a2','a3','a4','a5','a6','fromA','toA'].forEach((id,idx)=>{
    const el=document.getElementById(id); el.innerHTML='';
    keys.forEach(k=>{let o=document.createElement('option');o.value=k;o.text=DB[k].name;el.add(o);});
    el.value=keys[idx%keys.length];
  });
  const def=['SBER_TR','SHOVEL_INDEX','GOLD_1G','LADA_GRANTA','SQM_REALTY','BREAD_LOAF'];
  def.forEach((v,i)=>{if(DB[v])document.getElementById('a'+(i+1)).value=v;});
  const yi=document.getElementById('yrInputs'); yi.innerHTML='';
  YEARS.forEach(y=>{yi.innerHTML+=`<input id="p_${y}" placeholder="${y} (₽)" type="number" step="any">`;});
  drawChart(); calcSwap();
}
function drawChart(){
  const cv=document.getElementById('cv'), ctx=cv.getContext('2d'), W=cv.width, H=cv.height;
  ctx.fillStyle='#0d1117'; ctx.fillRect(0,0,W,H);
  const picks=['a1','a2','a3','a4','a5','a6'].map(id=>document.getElementById(id).value);
  const series=picks.map((k,i)=>{
    const pr=DB[k].prices_rub, base=pr[2015]||Object.values(pr)[0];
    return {name:DB[k].name, col:COLS[i], vals:YEARS.map(y=>pr[y]?Math.round(pr[y]/base*100):null)};
  });
  const maxV=Math.max(...series.flatMap(s=>s.vals.filter(v=>v!==null)))*1.12;
  const pL=85, pR=370, pT=60, pB=55, pw=W-pL-pR, ph=H-pT-pB;
  ctx.fillStyle='#f0f6fc'; ctx.font='bold 20px Segoe UI';
  ctx.fillText('Индекс роста цены и покупательной способности (2015 = 100%)',28,34);
  for(let g=0;g<=5;g++){
    let v=Math.round(maxV/5*g), y=pT+ph-(v/maxV)*ph;
    ctx.strokeStyle='#21262d'; ctx.lineWidth=1.5; ctx.beginPath(); ctx.moveTo(pL,y); ctx.lineTo(pL+pw,y); ctx.stroke();
    ctx.fillStyle='#8b949e'; ctx.font='14px Segoe UI'; ctx.fillText(v+'%',16,y+5);
  }
  YEARS.forEach((yr,i)=>{let x=pL+(i/(YEARS.length-1))*pw; ctx.fillStyle='#c9d1d9'; ctx.font='bold 14px Segoe UI'; ctx.fillText(yr,x-18,pT+ph+28);});
  series.forEach((s,si)=>{
    ctx.strokeStyle=s.col; ctx.lineWidth=3.5; ctx.beginPath(); let started=false;
    s.vals.forEach((v,i)=>{if(v===null)return; let x=pL+(i/(YEARS.length-1))*pw, y=pT+ph-(v/maxV)*ph;
      if(!started){ctx.moveTo(x,y);started=true;}else ctx.lineTo(x,y);});
    ctx.stroke();
    s.vals.forEach((v,i)=>{if(v===null)return; let x=pL+(i/(YEARS.length-1))*pw, y=pT+ph-(v/maxV)*ph;
      ctx.fillStyle=s.col; ctx.beginPath(); ctx.arc(x,y,5,0,Math.PI*2); ctx.fill();});
    let ly=pT+22+si*72, lx=pL+pw+24, last=s.vals.filter(v=>v!==null).slice(-1)[0];
    ctx.fillStyle=s.col; ctx.fillRect(lx,ly-12,14,14);
    ctx.fillStyle='#f0f6fc'; ctx.font='bold 15px Segoe UI'; ctx.fillText(s.name.slice(0,30),lx+22,ly);
    ctx.fillStyle=s.col; ctx.font='bold 14px Segoe UI'; ctx.fillText('2026: '+last+'%  (рост x'+(last/100).toFixed(2)+')',lx+22,ly+21);
  });
}
function calcSwap(){
  const amt=parseFloat(document.getElementById('amt').value)||1, f=document.getElementById('fromA').value, y=document.getElementById('fromY').value, t=document.getElementById('toA').value;
  const rub=amt*DB[f].prices_rub[y], qty=rub/DB[t].prices_rub[2026], mult=(DB[f].prices_rub[2026]/DB[f].prices_rub[y]).toFixed(2);
  document.getElementById('swapRes').innerHTML=`<b>${amt} ${DB[f].unit} «${DB[f].name}» (${y})</b> = ${rub.toLocaleString()} ₽<br>→ В 2026 году это: <b>${qty.toFixed(2)} ${DB[t].unit} «${DB[t].name}»</b><br>📈 Рост цены с ${y} по 2026: <b>x${mult}</b> (${DB[f].source})`;
}
async function addAsset(){
  const prices={}; YEARS.forEach(y=>{let v=document.getElementById('p_'+y).value; if(v)prices[y]=parseFloat(v);});
  await fetch('/api/add',{method:'POST',body:JSON.stringify({code:document.getElementById('cCode').value,name:document.getElementById('cName').value,unit:document.getElementById('cUnit').value,prices_rub:prices})});
  await init(); alert('Актив добавлен в базу и появился в выпадающих списках!');
}
async function runAudit(){
  const r=await (await fetch('/api/audit',{method:'POST',body:JSON.stringify({text:document.getElementById('txtIn').value})})).json();
  document.getElementById('audRes').innerHTML=`Бейдж: <b>${r.audit_badge}</b><br>`+r.details.map(d=>`• ${d.asset} (${d.year}): заявлено ${d.claimed}, факт ${d.actual_rub} ₽ → <b>${d.status}</b>`).join('<br>');
}
async function exportPng(){
  const dataUrl=document.getElementById('cv').toDataURL('image/png');
  await fetch('/api/save_png',{method:'POST',body:JSON.stringify({img:dataUrl})});
  alert('Крупный график (1320x520) сохранён в assets/purchasing_power_chart.png!');
}
init();
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/assets":
            self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.end_headers()
            self.wfile.write(json.dumps(get_merged_assets(), ensure_ascii=False).encode("utf-8"))
        else:
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
            self.wfile.write((HTML_PAGE + HTML_SCRIPT).encode("utf-8"))

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])).decode("utf-8"))
        if self.path == "/api/add":
            save_custom_asset(body)
        elif self.path == "/api/save_png":
            raw = base64.b64decode(body["img"].split(",", 1)[1])
            os.makedirs("assets", exist_ok=True)
            with open("assets/purchasing_power_chart.png", "wb") as f: f.write(raw)
        elif self.path == "/api/audit":
            from hallucination_meter import audit_text_claims
            self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.end_headers()
            self.wfile.write(json.dumps(audit_text_claims(body.get("text", "")), ensure_ascii=False).encode("utf-8"))
            return
        self.send_response(200); self.end_headers(); self.wfile.write(b"OK")


if __name__ == "__main__":
    srv = HTTPServer(("127.0.0.1", 8765), Handler)
    webbrowser.open("http://" + "127.0.0.1:8765")
    srv.serve_forever()
