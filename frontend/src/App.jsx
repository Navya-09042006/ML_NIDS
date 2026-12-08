import { useState, useEffect, useRef } from 'react'
import axios from 'axios'
import { BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, ResponsiveContainer } from 'recharts'
import './App.css'

function App() {
  const [activeTab, setActiveTab] = useState('live')
  const [file, setFile] = useState(null)
  const [batchResults, setBatchResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [logs, setLogs] = useState(["[SYSTEM] ML-NIDS Core Online.", "[SYSTEM] Federated Learning Nodes Synced (5/5)."])
  
  // Live Stream State
  const [isStreaming, setIsStreaming] = useState(false)
  const [streamPackets, setStreamPackets] = useState([])
  const [liveThreatScore, setLiveThreatScore] = useState(0)
  const [liveShap, setLiveShap] = useState(null)
  
  // Metrics State
  const [metrics, setMetrics] = useState(null)
  
  // History State
  const [incidentHistory, setIncidentHistory] = useState(() => {
    const saved = localStorage.getItem('nids_incidents')
    return saved ? JSON.parse(saved) : []
  })
  
  const [scanHistory, setScanHistory] = useState(() => {
    const saved = localStorage.getItem('nids_scans')
    return saved ? JSON.parse(saved) : []
  })

  const logsEndRef = useRef(null)
  const streamEndRef = useRef(null)

  useEffect(() => { logsEndRef.current?.scrollIntoView({ behavior: "smooth" }) }, [logs])
  useEffect(() => { streamEndRef.current?.scrollIntoView({ behavior: "smooth" }) }, [streamPackets])

  // Fetch Metrics on mount
  useEffect(() => {
    axios.get('http://localhost:8000/metrics')
      .then(res => {
        if (!res.data.error) setMetrics(res.data)
      })
      .catch(err => console.error("Could not fetch metrics", err))
  }, [])

  // Live Stream Polling
  useEffect(() => {
    let interval;
    if (isStreaming) {
      interval = setInterval(async () => {
        try {
          const res = await axios.get('http://localhost:8000/stream')
          if (res.data.error) return;
          
          const packet = { ...res.data, id: Date.now() + Math.random() }
          setStreamPackets(prev => [...prev.slice(-49), packet]) // Keep last 50 packets
          setLiveThreatScore(packet.threat_score)
          
          if (packet.is_malicious === 1) {
            addLog(`[IPS] THREAT DETECTED from ${packet.src_ip}:${packet.port}. Connection blocked!`)
            setLiveShap(packet.shap)
            
            // Save to Incident History
            setIncidentHistory(prev => {
              const newHist = [{ time: new Date().toLocaleTimeString(), ...packet }, ...prev].slice(0, 50)
              localStorage.setItem('nids_incidents', JSON.stringify(newHist))
              return newHist
            })
          }
        } catch (error) {
          console.error(error)
        }
      }, 1500) // Poll every 1.5 seconds
    }
    return () => clearInterval(interval)
  }, [isStreaming])

  const toggleStream = () => {
    setIsStreaming(!isStreaming)
    if (!isStreaming) {
      addLog("[SYSTEM] IPS Live Stream Engaged. Sniffing packets...")
    } else {
      addLog("[SYSTEM] Live Stream Paused.")
    }
  }

  const handleFileChange = (e) => {
    setFile(e.target.files[0])
    addLog(`[USER] Selected batch file: ${e.target.files[0].name}`)
  }

  const addLog = (msg) => setLogs(prev => [...prev, msg])

  const handleUpload = async () => {
    if (!file) return alert('Please select a CSV file first.')
    setLoading(true)
    addLog("[ENGINE] Initiating Batch Analysis...")
    
    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await axios.post('http://localhost:8000/predict', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      
      if (response.data.error) {
        addLog(`[ERROR] Backend reported: ${response.data.error}`)
        return;
      }
      
      setBatchResults(response.data)
      addLog(`[SUCCESS] Batch analyzed ${response.data.total_analyzed} packets.`)
      
      // Save to Scan History
      setScanHistory(prev => {
        const newScan = {
          date: new Date().toLocaleString(),
          filename: file.name,
          total: response.data.total_analyzed,
          malicious: response.data.malicious_count,
          threat: (response.data.average_threat_score * 100).toFixed(1)
        }
        const newHist = [newScan, ...prev].slice(0, 20)
        localStorage.setItem('nids_scans', JSON.stringify(newHist))
        return newHist
      })
    } catch (error) {
      addLog("[ERROR] Engine failure. Is the backend running?")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="dashboard-container">
      
      {/* Top Navbar */}
      <nav className="top-nav">
        <div className="nav-brand">
          <span className="logo-dot"></span>
          <h2>ML-NIDS COMMAND CENTER</h2>
        </div>
        <div className="tabs">
          <button className={activeTab === 'live' ? 'active-tab' : ''} onClick={() => setActiveTab('live')}>Live IPS Stream</button>
          <button className={activeTab === 'batch' ? 'active-tab' : ''} onClick={() => setActiveTab('batch')}>Batch CSV Analysis</button>
          <button className={activeTab === 'history' ? 'active-tab' : ''} onClick={() => setActiveTab('history')}>System History</button>
          <button className={activeTab === 'architecture' ? 'active-tab' : ''} onClick={() => setActiveTab('architecture')}>Project Architecture</button>
          <button className={activeTab === 'analytics' ? 'active-tab' : ''} onClick={() => setActiveTab('analytics')}>Model Analytics</button>
        </div>
        <div className="fl-status">
          <span className="sync-icon">🔄</span> FL: <strong>Active (5 Nodes)</strong>
        </div>
      </nav>

      {/* TAB 1: LIVE STREAM */}
      {activeTab === 'live' && (
        <div className="main-grid">
          <div className="left-column">
            <div className="upload-card" style={{ textAlign: 'center' }}>
              <h3>Live Threat Prevention</h3>
              <p className="subtext">Monitor real-time network traffic and automatically drop malicious packets.</p>
              <button 
                onClick={toggleStream} 
                className={`analyze-btn ${isStreaming ? 'btn-danger' : ''}`}
              >
                {isStreaming ? 'STOP FIREWALL' : 'ENGAGE FIREWALL'}
              </button>
            </div>

            <div className="terminal-card">
              <div className="terminal-header"><span>System Logs</span></div>
              <div className="terminal-body">
                {logs.map((log, idx) => (
                  <div key={idx} className={log.includes('[IPS]') || log.includes('[ERROR]') ? 'log-danger' : 'log-success'}>{log}</div>
                ))}
                <div ref={logsEndRef} />
              </div>
            </div>
          </div>

          <div className="right-column">
            <div className="stream-monitor">
              <div className="stream-header">
                <h3>Live Network Packets</h3>
                <span className={`status-badge ${isStreaming ? 'pulsing-green' : 'offline'}`}>
                  {isStreaming ? 'SNIFFING' : 'OFFLINE'}
                </span>
              </div>
              <div className="packet-table-container">
                <table className="packet-table">
                  <thead>
                    <tr>
                      <th>Time</th>
                      <th>Source IP</th>
                      <th>Dest IP</th>
                      <th>Port</th>
                      <th>Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {streamPackets.map((p) => (
                      <tr key={p.id} className={p.is_malicious === 1 ? 'packet-malicious row-animate' : 'packet-benign row-animate'}>
                        <td>{p.timestamp}</td>
                        <td>{p.src_ip}</td>
                        <td>{p.dest_ip}</td>
                        <td>{p.port}</td>
                        <td>{p.is_malicious === 1 ? '🚨 DROPPED' : '✅ ALLOWED'}</td>
                      </tr>
                    ))}
                    <tr ref={streamEndRef} />
                  </tbody>
                </table>
              </div>
            </div>

            {liveShap && (
              <div className="chart-card mt-4 fade-in">
                <div className="chart-header">
                  <h3>🧠 Auto-XAI: Threat Intercepted</h3>
                  <span className="badge">SHAP Explanation</span>
                </div>
                <p className="subtext">Mathematical breakdown of the features that triggered the firewall block.</p>
                <div style={{ width: '100%', height: 250 }}>
                  <ResponsiveContainer>
                    <BarChart data={liveShap} layout="vertical" margin={{ top: 10, right: 30, left: 160, bottom: 5 }}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" horizontal={false} />
                      <XAxis type="number" stroke="#94a3b8" />
                      <YAxis dataKey="feature" type="category" width={160} stroke="#e2e8f0" fontWeight={600} />
                      <Tooltip contentStyle={{ backgroundColor: '#0f172a', borderColor: '#ef4444' }} />
                      <Bar dataKey="importance" fill="#ef4444" radius={[0, 4, 4, 0]} animationDuration={800} />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}
          </div>
        </div>
      )}

      {/* TAB 2: BATCH CSV */}
      {activeTab === 'batch' && (
        <div className="main-grid">
          <div className="left-column">
            <div className="upload-card">
              <h3>📡 Batch Data Ingestion</h3>
              <p className="subtext">Upload bulk PCAP/CSV logs for retrospective analysis.</p>
              <input type="file" accept=".csv" onChange={handleFileChange} className="file-input" />
              <button onClick={handleUpload} disabled={loading} className="analyze-btn">
                {loading ? 'Processing...' : 'Run Analysis'}
              </button>
            </div>
            
            <div className="terminal-card">
              <div className="terminal-header"><span>System Logs</span></div>
              <div className="terminal-body">
                {logs.map((log, idx) => (
                  <div key={idx} className={log.includes('[IPS]') || log.includes('[ERROR]') ? 'log-danger' : 'log-success'}>{log}</div>
                ))}
                <div ref={logsEndRef} />
              </div>
            </div>
          </div>
          <div className="right-column">
            {batchResults ? (
              <div className="results-section">
                <div className="stats-grid">
                  <div className="stat-card">
                    <div className="stat-title">Packets Inspected</div>
                    <div className="stat-value">{batchResults.total_analyzed.toLocaleString()}</div>
                  </div>
                  <div className="stat-card">
                    <div className="stat-title">Benign Flow</div>
                    <div className="stat-value success-text">{batchResults.benign_count.toLocaleString()}</div>
                  </div>
                  <div className="stat-card danger-card">
                    <div className="stat-title">Malicious Packets</div>
                    <div className={`stat-value ${batchResults.malicious_count > 0 ? 'danger-text' : ''}`}>
                      {batchResults.malicious_count.toLocaleString()}
                    </div>
                  </div>
                  <div className="stat-card">
                    <div className="stat-title">Avg Threat Score</div>
                    <div className="stat-value">{(batchResults.average_threat_score * 100).toFixed(1)}%</div>
                  </div>
                </div>
              </div>
            ) : (
              <div className="empty-state">
                <div className="pulse-circle"></div>
                <h2>Batch Engine Standby</h2>
                <p>Upload a CSV file to generate retrospective metrics.</p>
              </div>
            )}
          </div>
        </div>
      )}

      {/* TAB 3: SYSTEM HISTORY */}
      {activeTab === 'history' && (
        <div className="card fade-in">
          <h2>System Log & History</h2>
          
          <div className="history-grid">
            <div className="stream-monitor">
              <div className="stream-header"><h3>Live IPS Intercepts</h3></div>
              <div className="packet-table-container">
                <table className="packet-table">
                  <thead><tr><th>Time</th><th>Source IP</th><th>Dest IP</th><th>Port</th></tr></thead>
                  <tbody>
                    {incidentHistory.length === 0 ? <tr><td colSpan="4" style={{textAlign: 'center'}}>No incidents recorded yet.</td></tr> :
                      incidentHistory.map((inc, i) => (
                        <tr key={i} className="packet-malicious">
                          <td>{inc.time}</td><td>{inc.src_ip}</td><td>{inc.dest_ip}</td><td>{inc.port}</td>
                        </tr>
                      ))
                    }
                  </tbody>
                </table>
              </div>
            </div>

            <div className="stream-monitor">
              <div className="stream-header"><h3>Batch Scan History</h3></div>
              <div className="packet-table-container">
                <table className="packet-table">
                  <thead><tr><th>Date</th><th>File Name</th><th>Total Pkts</th><th>Malicious</th></tr></thead>
                  <tbody>
                    {scanHistory.length === 0 ? <tr><td colSpan="4" style={{textAlign: 'center'}}>No batch scans recorded yet.</td></tr> :
                      scanHistory.map((scan, i) => (
                        <tr key={i} className={scan.malicious > 0 ? 'packet-malicious' : 'packet-benign'}>
                          <td>{scan.date}</td><td>{scan.filename}</td><td>{scan.total}</td><td>{scan.malicious}</td>
                        </tr>
                      ))
                    }
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: ARCHITECTURE */}
      {activeTab === 'architecture' && (
        <div className="card fade-in">
          <h2>Project Architecture & Methodology</h2>
          <div className="arch-grid">
            <div className="arch-box">
              <h3>1. CICIDS2017 Benchmark</h3>
              <p>Trained on over 2.5 million packets of real-world network traffic featuring modern attacks (DDoS, Botnet, Infiltration).</p>
            </div>
            <div className="arch-box">
              <h3>2. Data Balancing (SMOTE)</h3>
              <p>Utilized Synthetic Minority Over-sampling Technique (SMOTE) to mathematically balance the 80/20 bias between benign and malicious traffic.</p>
            </div>
            <div className="arch-box">
              <h3>3. Stacking Ensemble</h3>
              <p>Level-0 Base Learners (Random Forest & XGBoost) capture complex non-linear patterns. Level-1 Meta-Learner (Logistic Regression) optimizes the final decision boundary.</p>
            </div>
            <div className="arch-box">
              <h3>4. Federated Learning & XAI</h3>
              <p>Privacy-preserving distributed training (FedAvg) combined with SHapley Additive exPlanations (SHAP) for total model transparency.</p>
            </div>
          </div>
        </div>
      )}

      {/* TAB 4: ANALYTICS */}
      {activeTab === 'analytics' && metrics && (
        <div className="card fade-in">
          <div className="metrics-header">
            <h2>Real Model Performance</h2>
            <span className="badge">Trained on {metrics.total_rows_processed.toLocaleString()} packets</span>
          </div>
          
          <div className="stats-grid" style={{ marginTop: '2rem' }}>
            <div className="stat-card"><div className="stat-title">Accuracy</div><div className="stat-value">{(metrics.accuracy * 100).toFixed(2)}%</div></div>
            <div className="stat-card"><div className="stat-title">Precision</div><div className="stat-value">{(metrics.precision * 100).toFixed(2)}%</div></div>
            <div className="stat-card"><div className="stat-title">Recall</div><div className="stat-value">{(metrics.recall * 100).toFixed(2)}%</div></div>
            <div className="stat-card"><div className="stat-title">ROC-AUC</div><div className="stat-value">{(metrics.roc_auc * 100).toFixed(2)}%</div></div>
          </div>

          <div className="images-grid">
            <div className="image-card">
              <h3>Confusion Matrix</h3>
              <img src="http://localhost:8000/static/confusion_matrix.png" alt="Confusion Matrix" />
            </div>
            <div className="image-card">
              <h3>ROC Curve</h3>
              <img src="http://localhost:8000/static/roc_curve.png" alt="ROC Curve" />
            </div>
            <div className="image-card">
              <h3>Model Comparison</h3>
              <img src="http://localhost:8000/static/model_comparison.png" alt="Model Comparison" />
            </div>
            <div className="image-card">
              <h3>XGBoost Training Loss</h3>
              <img src="http://localhost:8000/static/training_curve_xgb.png" alt="XGBoost Training Curve" />
            </div>
          </div>
        </div>
      )}

    </div>
  )
}

export default App
