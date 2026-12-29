import { useEffect, useRef, useState } from "react";
import {
  ShieldCheck, ShieldAlert, MessageSquare, Link2,
  ImagePlus, Activity, GitBranch, ScanLine, UploadCloud,
  AlertTriangle, CheckCircle2, LoaderCircle, ArrowRight,
  LockKeyhole, Cpu, X
} from "lucide-react";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip,
  ResponsiveContainer, CartesianGrid
} from "recharts";
import { motion } from "framer-motion";
import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const modes = [
  { id: "text", label: "Text Scanner", icon: MessageSquare },
  { id: "url", label: "URL Scanner", icon: Link2 },
  { id: "image", label: "Screenshot", icon: ImagePlus }
];

function App() {
  const [mode, setMode] = useState("text");
  const [input, setInput] = useState("");
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [metrics, setMetrics] = useState(null);
  const [online, setOnline] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [dragging, setDragging] = useState(false);
  const fileRef = useRef(null);

  useEffect(() => {
    fetch(`${API}/api/health`)
      .then(res => {
        if (!res.ok) throw new Error();
        setOnline(true);
      })
      .catch(() => setOnline(false));

    fetch(`${API}/api/metrics`)
      .then(res => {
        if (!res.ok) throw new Error();
        return res.json();
      })
      .then(setMetrics)
      .catch(() => setMetrics(null));
  }, []);

  function changeMode(value) {
    setMode(value);
    setInput("");
    setFile(null);
    setResult(null);
    setError("");
  }

  function selectFile(selected) {
    if (!selected) return;

    if (!["image/png", "image/jpeg", "image/webp"].includes(selected.type)) {
      setError("Please select a PNG, JPEG or WEBP image.");
      return;
    }

    if (selected.size > 5 * 1024 * 1024) {
      setError("Image must be smaller than 5 MB.");
      return;
    }

    setFile(selected);
    setError("");
    setResult(null);
  }

  async function scan() {
    setError("");
    setResult(null);

    if (mode === "image" && !file) {
      setError("Please upload a screenshot.");
      return;
    }

    if (mode !== "image" && !input.trim()) {
      setError("Please enter something to analyze.");
      return;
    }

    setLoading(true);

    try {
      let options;

      if (mode === "image") {
        const form = new FormData();
        form.append("file", file);

        options = {
          method: "POST",
          body: form
        };
      } else {
        options = {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(
            mode === "text"
              ? { message: input }
              : { url: input }
          )
        };
      }

      const response = await fetch(
        `${API}/api/scan/${mode}`,
        options
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Unable to analyze the input."
        );
      }

      setResult(data);
      setOnline(true);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Cannot connect to backend. Check whether FastAPI is running."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  const analysis = result?.analysis || result;
  const score = analysis?.risk_score || 0;
  const risk = analysis?.risk_level || "Low";

  const riskColor =
    risk === "High" ? "#fb7185" :
    risk === "Medium" ? "#fbbf24" :
    "#34d399";

  const warnings =
    analysis?.warning_signs || analysis?.warnings || [];

  const chartData = metrics
    ? Object.entries(metrics.model_comparison || {}).map(
        ([name, value]) => ({
          name,
          score: Number((value.cv_f1 * 100).toFixed(2))
        })
      )
    : [];

  return (
    <div className="app">
      <header className="navbar">
        <a href="#" className="brand">
          <div className="brand-icon">
            <ShieldCheck size={26} />
          </div>
          <div>
            ScamLens<span> AI</span>
            <small>INTELLIGENT SECURITY</small>
          </div>
        </a>

        <nav>
          <a href="#scanner">Scanner</a>
          <a href="#analytics">Analytics</a>
          <a
            href="https://GitBranch.com/Chabil-Krishna/scamlens-ai"
            target="_blank"
            rel="noreferrer"
          >
            <GitBranch size={18} /> GitHub
          </a>
        </nav>

        <div className={`connection ${online ? "online" : "offline"}`}>
          <i />
          {online ? "System online" : "Backend offline"}
        </div>
      </header>

      <main className="container">
        <section className="hero">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
          >
            <div className="eyebrow">
              <ShieldCheck size={15} />
              AI-POWERED THREAT DETECTION
            </div>

            <h1>
              Think before
              <br />
              <span>you click.</span>
            </h1>

            <p>
              Detect suspicious messages, phishing links and
              fraudulent screenshots using intelligent machine
              learning and hybrid threat analysis.
            </p>
          </motion.div>

          <div className="hero-visual">
            <div className="orbit orbit-one" />
            <div className="orbit orbit-two" />
            <div className="orbit orbit-three" />
            <div className="hero-shield">
              <ShieldCheck size={92} strokeWidth={1.3} />
            </div>
          </div>
        </section>

        <section className="feature-strip">
          <div><Cpu /> Machine Learning</div>
          <div><ScanLine /> OCR Analysis</div>
          <div><ShieldAlert /> Hybrid Detection</div>
          <div><LockKeyhole /> No Link Visits</div>
        </section>

        <section id="scanner" className="scanner-section">
          <div className="section-heading">
            <div>
              <span className="section-label">01 / THREAT SCANNER</span>
              <h2>Analyze a potential threat</h2>
            </div>
            <Activity className="accent" />
          </div>

          <div className="scanner-grid">
            <div className="panel input-panel">
              <div className="tabs">
                {modes.map(item => {
                  const Icon = item.icon;

                  return (
                    <button
                      key={item.id}
                      disabled={loading}
                      className={mode === item.id ? "tab active" : "tab"}
                      onClick={() => changeMode(item.id)}
                    >
                      <Icon size={17} />
                      {item.label}
                    </button>
                  );
                })}
              </div>

              {mode === "text" && (
                <>
                  <label>Suspicious message</label>
                  <textarea
                    value={input}
                    maxLength={10000}
                    disabled={loading}
                    onChange={e => setInput(e.target.value)}
                    placeholder="Paste an SMS, email or suspicious WhatsApp message here..."
                  />
                  <div className="input-footer">
                    <button
                      className="sample"
                      disabled={loading}
                      onClick={() => setInput(
                        "URGENT! Your bank account will be blocked. Update your KYC immediately and share your OTP."
                      )}
                    >
                      Try a sample message
                    </button>
                    <small>{input.length}/10000</small>
                  </div>
                </>
              )}

              {mode === "url" && (
                <>
                  <label>Suspicious URL</label>
                  <input
                    className="url-input"
                    value={input}
                    maxLength={4096}
                    disabled={loading}
                    onChange={e => setInput(e.target.value)}
                    placeholder="https://example.com"
                  />
                  <p className="muted">
                    Links are analyzed without visiting their destination.
                  </p>
                  <button
                    className="sample"
                    disabled={loading}
                    onClick={() => setInput(
                      "http://paypal-account-verify.example.com/login"
                    )}
                  >
                    Try a sample URL
                  </button>
                </>
              )}

              {mode === "image" && (
                <>
                  <label>Upload a screenshot</label>

                  <input
                    type="file"
                    ref={fileRef}
                    accept="image/png,image/jpeg,image/webp"
                    hidden
                    disabled={loading}
                    onChange={e => selectFile(e.target.files[0])}
                  />

                  <button
                    className={`dropzone ${dragging ? "dragging" : ""}`}
                    disabled={loading}
                    onClick={() => fileRef.current.click()}
                    onDragOver={e => {
                      e.preventDefault();
                      setDragging(true);
                    }}
                    onDragLeave={() => setDragging(false)}
                    onDrop={e => {
                      e.preventDefault();
                      setDragging(false);
                      if (!loading) selectFile(e.dataTransfer.files[0]);
                    }}
                  >
                    <UploadCloud size={38} />
                    <strong>
                      {file ? file.name : "Drop your screenshot here"}
                    </strong>
                    <span>or click to browse</span>
                    <small>PNG, JPEG, WEBP · Maximum 5 MB</small>
                  </button>

                  {file && (
                    <button
                      className="sample remove"
                      disabled={loading}
                      onClick={() => setFile(null)}
                    >
                      <X size={14} /> Remove file
                    </button>
                  )}
                </>
              )}

              {error && (
                <div className="error">
                  <AlertTriangle size={18} />
                  {error}
                </div>
              )}

              <button
                className="scan-button"
                onClick={scan}
                disabled={loading}
              >
                {loading ? (
                  <>
                    <LoaderCircle className="spin" size={20} />
                    Analyzing threat...
                  </>
                ) : (
                  <>
                    <ScanLine size={20} />
                    Analyze Threat
                    <ArrowRight size={18} />
                  </>
                )}
              </button>

              <div className="privacy-note">
                <LockKeyhole size={13} />
                No account required. Avoid uploading sensitive personal data.
              </div>
            </div>

            <div className="panel result-panel" aria-live="polite">
              {!analysis ? (
                <div className="empty-result">
                  <div className="empty-icon">
                    <ShieldCheck size={45} strokeWidth={1.4} />
                  </div>
                  <h3>Awaiting analysis</h3>
                  <p>
                    Submit a message, link or screenshot to
                    generate a detailed threat assessment.
                  </p>
                </div>
              ) : (
                <motion.div
                  initial={{ opacity: 0, y: 12 }}
                  animate={{ opacity: 1, y: 0 }}
                >
                  <div className="result-header">
                    <span>THREAT ASSESSMENT</span>
                    <span style={{ color: riskColor }}>
                      ● {risk} Risk
                    </span>
                  </div>

                  <div
                    className="risk-ring"
                    style={{
                      background: `conic-gradient(${riskColor} ${score}%, #1c293b 0)`
                    }}
                  >
                    <div className="ring-inner">
                      <strong style={{ color: riskColor }}>
                        {score}
                      </strong>
                      <small>OUT OF 100</small>
                    </div>
                  </div>

                  {analysis.ml_spam_score !== undefined && (
                    <div className="score-breakdown">
                      {[
                        ["ML Spam Score", analysis.ml_spam_score],
                        ["Rule Score", analysis.rule_score],
                        ["URL Score", analysis.url_score]
                      ].map(([label, value]) => (
                        <div key={label}>
                          <div className="score-label">
                            <span>{label}</span>
                            <strong>{value}</strong>
                          </div>
                          <div className="progress">
                            <div style={{ width: `${value}%` }} />
                          </div>
                        </div>
                      ))}
                    </div>
                  )}

                  <h3 className="warning-heading">
                    Detected indicators
                  </h3>

                  {warnings.length ? warnings.map((warning, i) => (
                    <div className="warning-item" key={i}>
                      <AlertTriangle size={16} />
                      {warning}
                    </div>
                  )) : (
                    <div className="safe-item">
                      <CheckCircle2 size={16} />
                      No configured text indicators detected.
                    </div>
                  )}

                  {analysis.detected_urls?.map((url, i) => (
                    <div className="url-result" key={i}>
                      <strong>{url.domain}</strong>
                      <p>URL risk: {url.risk_level}</p>
                      {url.warnings.map((warning, j) => (
                        <small key={j}>{warning}</small>
                      ))}
                    </div>
                  ))}

                  {result.extracted_text && (
                    <div className="extracted">
                      <h4>Extracted screenshot text</h4>
                      <p>{result.extracted_text}</p>
                    </div>
                  )}

                  <div className="recommendation">
                    <ShieldCheck size={20} />
                    <div>
                      <strong>Recommendation</strong>
                      <p>
                        {analysis.recommendation ||
                          "Verify the destination through official channels before opening this link."}
                      </p>
                    </div>
                  </div>

                  <p className="disclaimer">
                    Risk scores are heuristic assessments, not
                    verified probabilities of fraud.
                  </p>
                </motion.div>
              )}
            </div>
          </div>
        </section>

        <section id="analytics" className="analytics">
          <div className="section-heading">
            <div>
              <span className="section-label">02 / MODEL INTELLIGENCE</span>
              <h2>Machine learning performance</h2>
            </div>
            <Activity className="accent" />
          </div>

          {metrics ? (
            <>
              <div className="metric-grid">
                {Object.entries(metrics.test_metrics).map(
                  ([name, value]) => (
                    <div className="panel metric-card" key={name}>
                      <span>{name.replaceAll("_", " ")}</span>
                      <strong>{(value * 100).toFixed(2)}%</strong>
                      <small>Held-out SMS test set</small>
                    </div>
                  )
                )}
              </div>

              <div className="panel chart-panel">
                <div className="chart-heading">
                  <div>
                    <h3>Model comparison</h3>
                    <p className="muted">
                      Cross-validation F1 scores
                    </p>
                  </div>
                  <span className="model-badge">
                    {metrics.best_model}
                  </span>
                </div>

                <ResponsiveContainer width="100%" height={270}>
                  <BarChart data={chartData}>
                    <CartesianGrid
                      strokeDasharray="3 3"
                      stroke="#233146"
                      vertical={false}
                    />
                    <XAxis
                      dataKey="name"
                      stroke="#94a3b8"
                      fontSize={11}
                    />
                    <YAxis
                      domain={[0, 100]}
                      stroke="#94a3b8"
                      fontSize={12}
                    />
                    <Tooltip
                      cursor={{ fill: "#1c293b" }}
                      contentStyle={{
                        background: "#101b2b",
                        border: "1px solid #26374b",
                        borderRadius: "8px"
                      }}
                      formatter={value => [`${value}%`, "F1 Score"]}
                    />
                    <Bar
                      dataKey="score"
                      fill="#34d399"
                      radius={[6, 6, 0, 0]}
                      maxBarSize={80}
                    />
                  </BarChart>
                </ResponsiveContainer>

                <p className="disclaimer">
                  These metrics evaluate SMS spam classification,
                  not the complete hybrid scam detection system.
                </p>
              </div>
            </>
          ) : (
            <div className="panel">
              Model metrics unavailable. Check your backend connection.
            </div>
          )}
        </section>
      </main>

      <footer>
        <div>
          <ShieldCheck size={19} />
          ScamLens AI
        </div>
        <span>Built with Python, Machine Learning, FastAPI and React.</span>
        <a
          href="https://GitBranch.com/Chabil-Krishna/scamlens-ai"
          target="_blank"
          rel="noreferrer"
        >
          <GitBranch size={18} /> Source code
        </a>
      </footer>
    </div>
  );
}

export default App;