import React, { useState } from 'react';
import { api } from '../api';
import LoadingSpinner from '../components/LoadingSpinner';

const Predict = () => {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handlePredict = async () => {
    if (!text.trim()) return;
    try {
      setLoading(true);
      setError(null);
      const res = await api.predict(text);
      setResult(res);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to predict topic');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="animate-fade-in">
      <div className="page-header">
        <h1>Predict Topic</h1>
        <p>Enter custom text to analyze and predict its primary topic.</p>
      </div>

      <div className="card-glass mb-6">
        <div className="input-group">
          <label>Input Text</label>
          <textarea 
            className="input" 
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Paste an article or paragraph here..."
            style={{ minHeight: '150px' }}
          />
        </div>
        <button 
          className="btn btn-primary" 
          onClick={handlePredict}
          disabled={loading || !text.trim()}
        >
          {loading ? 'Analyzing...' : 'Predict Topic'}
        </button>
      </div>

      {error && <div className="toast error">❌ {error}</div>}

      {loading && <LoadingSpinner text="Analyzing semantic structure..." />}

      {result && !loading && (
        <div className="grid-2 animate-scale-in">
          <div className="card">
            <div className="section-title">🔮 Prediction Result</div>
            
            <div style={{ padding: '20px', background: 'var(--bg-input)', borderRadius: 'var(--radius-md)', marginBottom: '20px', textAlign: 'center' }}>
              <div style={{ fontSize: '0.9rem', color: 'var(--text-secondary)' }}>Dominant Topic</div>
              <div style={{ fontSize: '2rem', fontWeight: 800, color: 'var(--accent-primary)' }}>
                {result.predicted_topic_name}
              </div>
              <div style={{ marginTop: '10px' }}>
                <span className="badge badge-green">
                  Confidence: {(result.confidence * 100).toFixed(2)}%
                </span>
              </div>
            </div>

            <div style={{ marginBottom: '16px', fontWeight: 600 }}>Topic Distribution</div>
            {result.topic_scores.map((score, idx) => (
              <div key={idx} className="confidence-bar">
                <div className="label">{score.topic}</div>
                <div className="bar">
                  <div className="bar-fill" style={{ width: `${(score.score / Math.max(...result.topic_scores.map(s => s.score))) * 100}%`, background: `var(--topic-${idx % 10})` }} />
                </div>
                <div className="value">{score.score.toFixed(3)}</div>
              </div>
            ))}
          </div>

          <div className="flex-col gap-6">
            <div className="card">
              <div className="section-title">📊 Top Keywords for {result.predicted_topic_name}</div>
              <div className="keyword-tags">
                {result.top_words?.map((w, i) => (
                  <span key={i} className="keyword-tag">{w.word}</span>
                ))}
              </div>
            </div>

            {result.similar_documents && result.similar_documents.length > 0 && (
              <div className="card">
                <div className="section-title">🔍 Similar Documents</div>
                <div className="flex-col gap-4">
                  {result.similar_documents.map((doc, idx) => (
                    <div key={idx} style={{ padding: '12px', background: 'var(--bg-input)', borderRadius: 'var(--radius-sm)' }}>
                      <div className="flex justify-between mb-2">
                        <span style={{ fontSize: '0.8rem', fontWeight: 600 }}>Doc #{doc.doc_id}</span>
                        <span className="badge badge-purple">Sim: {(doc.similarity * 100).toFixed(1)}%</span>
                      </div>
                      {doc.category && <div className="badge badge-blue mb-2">{doc.category}</div>}
                      <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', margin: 0, display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical', overflow: 'hidden' }}>
                        {doc.text_snippet}
                      </p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

export default Predict;
