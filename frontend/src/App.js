import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [text, setText] = useState('');
  const [scanId, setScanId] = useState(null);
  const [results, setResults] = useState([]);

  const handleScan = async () => {
    try {
      const response = await axios.post('http://localhost:8000/scan', { text });
      setScanId(response.data.scanId);
      setResults(response.data.flagged);
    } catch (error) {
      alert('Error scanning text');
    }
  };

  return (
    <div style={{ padding: 20, fontFamily: 'Arial' }}>
      <h1>PolicyPulse Scanner</h1>
      <textarea
        rows="10"
        cols="100"
        placeholder="Paste your text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <br />
      <button onClick={handleScan} style={{ marginTop: 10 }}>Scan</button>

      {scanId && (
        <div>
          <h2>Results for Scan ID: {scanId}</h2>
          {results.length === 0 ? <p>No violations found.</p> :
            <ul>
              {results.map((item, idx) => (
                <li key={idx}>
                  <b>Line {item.line_number}:</b> {item.line} <br />
                  <i>{item.description} (Rule ID: {item.rule_id})</i>
                </li>
              ))}
            </ul>
          }
        </div>
      )}
    </div>
  );
}

export default App;