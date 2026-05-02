// app.js  -  Node.js + Express frontend for the research pipeline
// Usage:
//   1. npm install express
//   2. Place app.js and runner.py in the same folder as pipeline.py
//   3. node app.js
//   4. Open http://localhost:3000

const express = require("express");
const { spawn } = require("child_process");
const path = require("path");

const app = express();
const PORT = 3000;

// Directory where pipeline.py lives (same folder as this file)
const PROJECT_DIR = __dirname;
const RUNNER_PY = path.join(PROJECT_DIR, "runner.py");

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// ── HTML UI ───────────────────────────────────────────────────────────────────
const HTML = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Deep Research Agent</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=JetBrains+Mono:wght@400;500&family=DM+Sans:wght@300;400;500&display=swap');

*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{background:#0a0a0f;color:#e8e4dc;font-family:'DM Sans',sans-serif;min-height:100vh;
  background-image:radial-gradient(ellipse 80% 50% at 20% 10%,rgba(255,160,60,.07) 0%,transparent 60%),
  radial-gradient(ellipse 60% 40% at 80% 80%,rgba(255,90,50,.05) 0%,transparent 50%);}

.container{max-width:900px;margin:0 auto;padding:3rem 2rem}

.hero{text-align:center;padding:2.5rem 0 1rem;margin-bottom:2.5rem;border-bottom:1px solid rgba(255,160,60,.15)}
.hero-label{font-family:'JetBrains Mono',monospace;font-size:.7rem;letter-spacing:.25em;color:#ff9a2e;text-transform:uppercase;margin-bottom:.75rem}
.hero-title{font-family:'Playfair Display',serif;font-size:clamp(2.4rem,6vw,4rem);font-weight:900;line-height:1.05;
  background:linear-gradient(135deg,#fff5e8 30%,#ff9a2e 100%);-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;background-clip:text;margin-bottom:.5rem}
.hero-sub{font-size:1rem;color:rgba(232,228,220,.5);font-weight:300}

.input-card{background:rgba(255,255,255,.03);border:1px solid rgba(255,160,60,.2);border-radius:16px;padding:2rem;margin-bottom:2rem}
.input-card label{display:block;font-family:'JetBrains Mono',monospace;font-size:.75rem;letter-spacing:.12em;
  color:rgba(232,228,220,.6);text-transform:uppercase;margin-bottom:.6rem}
.input-card input{width:100%;background:rgba(255,255,255,.04);border:1px solid rgba(255,160,60,.3);
  border-radius:10px;color:#e8e4dc;font-family:'DM Sans',sans-serif;font-size:1rem;
  padding:.75rem 1rem;outline:none;transition:border-color .2s}
.input-card input:focus{border-color:#ff9a2e;box-shadow:0 0 0 3px rgba(255,154,46,.1)}
.input-card input::placeholder{color:rgba(232,228,220,.3)}

button.run-btn{width:100%;margin-top:1rem;background:linear-gradient(135deg,#ff9a2e,#ff5a32);
  color:#0a0a0f;border:none;border-radius:10px;padding:.75rem 2rem;font-family:'DM Sans',sans-serif;
  font-weight:500;font-size:.95rem;cursor:pointer;transition:opacity .2s,transform .15s}
button.run-btn:hover{opacity:.88;transform:translateY(-1px)}
button.run-btn:disabled{opacity:.4;cursor:not-allowed;transform:none}

.divider{border:none;height:1px;background:linear-gradient(to right,transparent,rgba(255,154,46,.2),transparent);margin:2.5rem 0}

.step-card{background:rgba(255,255,255,.025);border:1px solid rgba(255,255,255,.07);
  border-radius:14px;padding:1.4rem 1.75rem;margin-bottom:1rem;transition:border-color .3s,background .3s}
.step-card.active{border-color:rgba(255,154,46,.5);background:rgba(255,154,46,.04)}
.step-card.done{border-color:rgba(100,220,130,.35);background:rgba(100,220,130,.03)}
.step-header{display:flex;align-items:center;gap:.85rem;margin-bottom:.3rem}
.step-icon{font-size:1.1rem}
.step-meta{flex:1}
.step-num{font-family:'JetBrains Mono',monospace;font-size:.65rem;letter-spacing:.12em;color:rgba(232,228,220,.35);text-transform:uppercase}
.step-title{font-family:'Playfair Display',serif;font-size:1rem;font-weight:700;color:#e8e4dc}
.step-desc{font-size:.82rem;color:rgba(232,228,220,.45);line-height:1.55}
.badge{font-size:.68rem;font-family:'JetBrains Mono',monospace;border-radius:20px;padding:.2rem .65rem;white-space:nowrap}
.badge-waiting{background:rgba(255,255,255,.05);color:rgba(232,228,220,.3);border:1px solid rgba(255,255,255,.08)}
.badge-running{background:rgba(255,154,46,.15);color:#ff9a2e;border:1px solid rgba(255,154,46,.35)}
.badge-done{background:rgba(100,220,130,.12);color:#64dc82;border:1px solid rgba(100,220,130,.3)}

.progress-wrap{background:rgba(255,255,255,.06);border-radius:99px;height:4px;margin:1rem 0}
.progress-bar{height:4px;border-radius:99px;background:linear-gradient(to right,#ff9a2e,#ff5a32);width:0%;transition:width .4s ease}
.status-text{font-family:'JetBrains Mono',monospace;font-size:.75rem;color:#ff9a2e;margin-bottom:1rem;min-height:1.2em}

.tabs{display:flex;gap:.5rem;margin-bottom:1.5rem;border-bottom:1px solid rgba(255,255,255,.08)}
.tab-btn{background:none;border:none;border-bottom:2px solid transparent;color:rgba(232,228,220,.45);
  font-family:'DM Sans',sans-serif;font-size:.88rem;padding:.5rem 1rem .75rem;cursor:pointer;
  margin-bottom:-1px;width:auto;transition:color .2s,border-color .2s}
.tab-btn.active{color:#ff9a2e;border-bottom-color:#ff9a2e}
.tab-panel{display:none}.tab-panel.active{display:block}

.result-label{font-family:'JetBrains Mono',monospace;font-size:.68rem;letter-spacing:.18em;
  text-transform:uppercase;color:#ff9a2e;margin-bottom:.75rem}
.result-box{background:rgba(255,255,255,.025);border:1px solid rgba(255,255,255,.08);border-radius:12px;
  padding:1.4rem 1.6rem;font-size:.88rem;line-height:1.75;color:rgba(232,228,220,.82);
  white-space:pre-wrap;word-break:break-word;max-height:500px;overflow-y:auto}
.result-box.report{border-color:rgba(255,154,46,.2);background:rgba(255,154,46,.03)}
.result-box.critic{border-color:rgba(100,220,130,.2);background:rgba(100,220,130,.03)}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:1.25rem}

.download-btn{display:inline-block;margin-top:1.5rem;background:rgba(255,154,46,.1);
  border:1px solid rgba(255,154,46,.3);color:#ff9a2e;border-radius:10px;padding:.6rem 1.5rem;
  font-family:'DM Sans',sans-serif;font-size:.88rem;text-decoration:none;cursor:pointer;
  transition:background .2s;width:auto}
.download-btn:hover{background:rgba(255,154,46,.2)}

.error-box{background:rgba(255,70,70,.07);border:1px solid rgba(255,70,70,.3);border-radius:12px;
  padding:1.2rem 1.5rem;color:#ff8080;font-size:.82rem;font-family:'JetBrains Mono',monospace;
  white-space:pre-wrap;word-break:break-word;margin-top:1rem}

::-webkit-scrollbar{width:5px}
::-webkit-scrollbar-thumb{background:rgba(255,154,46,.3);border-radius:3px}
</style>
</head>
<body>
<div class="container">

  <div class="hero">
    <div class="hero-label">AI Research Pipeline</div>
    <div class="hero-title">Deep Research<br>Agent</div>
    <div class="hero-sub">Search &rarr; Scrape &rarr; Write &rarr; Critique, end-to-end</div>
  </div>

  <div class="input-card">
    <label for="topic">Research Topic</label>
    <input id="topic" type="text" placeholder="e.g. Latest advances in quantum error correction"/>
    <button class="run-btn" id="runBtn" onclick="runPipeline()">Run Research Pipeline &rarr;</button>
  </div>

  <hr class="divider" id="divider" style="display:none">

  <div id="pipeline" style="display:none">
    <div class="status-text" id="statusText"></div>
    <div class="progress-wrap"><div class="progress-bar" id="progressBar"></div></div>
    <div id="steps"></div>
  </div>

  <div class="error-box" id="errorBox" style="display:none"></div>

  <div id="results" style="display:none">
    <hr class="divider">
    <div class="tabs">
      <button class="tab-btn active" onclick="switchTab('report', this)">Report</button>
      <button class="tab-btn" onclick="switchTab('sources', this)">Sources</button>
      <button class="tab-btn" onclick="switchTab('critique', this)">Critique</button>
    </div>
    <div id="tab-report" class="tab-panel active">
      <div class="result-label">Final Research Report</div>
      <div class="result-box report" id="reportBox"></div>
    </div>
    <div id="tab-sources" class="tab-panel">
      <div class="two-col">
        <div>
          <div class="result-label">Search Results</div>
          <div class="result-box" id="searchBox"></div>
        </div>
        <div>
          <div class="result-label">Scraped Content</div>
          <div class="result-box" id="scrapedBox"></div>
        </div>
      </div>
    </div>
    <div id="tab-critique" class="tab-panel">
      <div class="result-label">Critic Feedback</div>
      <div class="result-box critic" id="criticBox"></div>
    </div>
    <button class="download-btn" onclick="downloadReport()">Download Report as .txt</button>
  </div>

</div>
<script>
var STEPS_META = [
  {num:"01", icon:"Search", title:"Search Agent",  desc:"Finding recent, reliable sources across the web"},
  {num:"02", icon:"Read",   title:"Reader Agent",  desc:"Scraping and extracting deeper content from top URLs"},
  {num:"03", icon:"Write",  title:"Writer Chain",  desc:"Synthesising research into a structured report"},
  {num:"04", icon:"Review", title:"Critic Chain",  desc:"Reviewing and scoring the report for quality"}
];

var reportText = "";

function buildSteps(activeStep, doneSteps) {
  return STEPS_META.map(function(s, i) {
    var idx = i + 1;
    var css = "", badge = "";
    if (doneSteps.indexOf(idx) !== -1) {
      css = "done";
      badge = '<span class="badge badge-done">done</span>';
    } else if (idx === activeStep) {
      css = "active";
      badge = '<span class="badge badge-running">running</span>';
    } else {
      css = "";
      badge = '<span class="badge badge-waiting">waiting</span>';
    }
    return '<div class="step-card ' + css + '">' +
      '<div class="step-header">' +
        '<span class="step-icon">[' + s.icon + ']</span>' +
        '<div class="step-meta">' +
          '<div class="step-num">STEP ' + s.num + '</div>' +
          '<div class="step-title">' + s.title + '</div>' +
        '</div>' +
        badge +
      '</div>' +
      '<div class="step-desc">' + s.desc + '</div>' +
    '</div>';
  }).join("");
}

function setProgress(pct, msg, color) {
  document.getElementById("progressBar").style.width = pct + "%";
  var st = document.getElementById("statusText");
  st.style.color = color || "#ff9a2e";
  st.textContent = msg;
}

function switchTab(name, btn) {
  document.querySelectorAll(".tab-panel").forEach(function(p) { p.classList.remove("active"); });
  document.querySelectorAll(".tab-btn").forEach(function(b) { b.classList.remove("active"); });
  document.getElementById("tab-" + name).classList.add("active");
  btn.classList.add("active");
}

function downloadReport() {
  var blob = new Blob([reportText], {type: "text/plain"});
  var a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "research_report.txt";
  a.click();
}

function showError(msg) {
  var eb = document.getElementById("errorBox");
  eb.textContent = "Error: " + msg;
  eb.style.display = "";
}

function runPipeline() {
  var topic = document.getElementById("topic").value.trim();
  if (!topic) return;

  document.getElementById("runBtn").disabled = true;
  document.getElementById("divider").style.display = "";
  document.getElementById("pipeline").style.display = "";
  document.getElementById("results").style.display = "none";
  document.getElementById("errorBox").style.display = "none";
  document.getElementById("steps").innerHTML = buildSteps(1, []);
  setProgress(8, "Search agent gathering sources...");

  fetch("/run", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({topic: topic})
  }).then(function(res) {
    if (!res.ok) { return res.text().then(function(t) { throw new Error(t); }); }
    var reader = res.body.getReader();
    var decoder = new TextDecoder();
    var buf = "";

    function read() {
      return reader.read().then(function(chunk) {
        if (chunk.done) return;
        buf += decoder.decode(chunk.value, {stream: true});
        var lines = buf.split("\\n");
        buf = lines.pop();

        lines.forEach(function(line) {
          if (line.indexOf("data:") !== 0) return;
          try {
            var data = JSON.parse(line.slice(5).trim());
            if (data.type === "step") {
              document.getElementById("steps").innerHTML = buildSteps(data.active, data.done);
              setProgress(data.progress, data.msg);
            } else if (data.type === "done") {
              document.getElementById("steps").innerHTML = buildSteps(5, [1,2,3,4]);
              setProgress(100, "Pipeline complete", "#64dc82");
              reportText = data.state.report || "";
              document.getElementById("reportBox").textContent  = data.state.report         || "";
              document.getElementById("searchBox").textContent  = (data.state.search_result  || "").slice(0, 3000);
              document.getElementById("scrapedBox").textContent = (data.state.scraped_content|| "").slice(0, 3000);
              document.getElementById("criticBox").textContent  = data.state.feedback        || "";
              document.getElementById("results").style.display = "";
              document.getElementById("runBtn").disabled = false;
            } else if (data.type === "error") {
              showError(data.message);
              document.getElementById("runBtn").disabled = false;
            }
          } catch(e) {}
        });
        return read();
      });
    }
    return read();
  }).catch(function(err) {
    showError(err.message);
    document.getElementById("runBtn").disabled = false;
  });
}
</script>
</body>
</html>`;

// ── Routes ────────────────────────────────────────────────────────────────────
app.get("/", function(req, res) {
  res.send(HTML);
});

app.post("/run", function(req, res) {
  var topic = req.body.topic;
  if (!topic) {
    return res.status(400).send("Missing topic");
  }

  // SSE headers
  res.setHeader("Content-Type", "text/event-stream");
  res.setHeader("Cache-Control", "no-cache");
  res.setHeader("Connection", "keep-alive");

  function send(obj) {
    res.write("data: " + JSON.stringify(obj) + "\n\n");
  }

  // Send initial event
  send({type:"step", active:1, done:[], progress:8, msg:"Search agent gathering sources..."});

  // Spawn runner.py — a clean separate file, no embedded strings
  var py = spawn("python", [RUNNER_PY, topic, PROJECT_DIR]);

  py.stdout.on("data", function(chunk) {
    var lines = chunk.toString().split("\n");
    lines.forEach(function(line) {
      if (line.indexOf("EVENT:") !== 0) return;
      try {
        var obj = JSON.parse(line.slice(6));
        send(obj);
        if (obj.type === "done" || obj.type === "error") {
          res.end();
        }
      } catch(e) {}
    });
  });

  py.stderr.on("data", function(d) {
    process.stderr.write(d);
  });

  py.on("close", function(code) {
    if (code !== 0) {
      send({type:"error", message:"Pipeline exited with code " + code});
    }
    res.end();
  });
});

// ── Start ─────────────────────────────────────────────────────────────────────
app.listen(PORT, function() {
  console.log("\nDeep Research Agent running at http://localhost:" + PORT + "\n");
});