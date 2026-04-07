import React, { useState, useEffect, useRef } from 'react';
import { api } from '../api';
import LoadingSpinner from '../components/LoadingSpinner';

const Dataset = () => {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [page, setPage] = useState(0);
  const [total, setTotal] = useState(0);
  const [uploading, setUploading] = useState(false);
  const limit = 20;

  const fileInputRef = useRef(null);

  useEffect(() => {
    fetchDocuments();
  }, [page]);

  const fetchDocuments = async () => {
    try {
      setLoading(true);
      const res = await api.getDocuments(limit, page * limit);
      setDocuments(res.documents || []);
      setTotal(res.total || 0);
      setError(null);
    } catch (err) {
      if (err.response && err.response.status === 404) {
        setDocuments([]);
        setTotal(0);
      } else {
        setError('Failed to fetch documents');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    try {
      setUploading(true);
      setError(null);
      await api.uploadDataset(file);
      alert('Dataset uploaded successfully! You can now select it when training the model.');
      if (fileInputRef.current) fileInputRef.current.value = '';
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to upload dataset');
    } finally {
      setUploading(false);
    }
  };

  const totalPages = Math.ceil(total / limit);

  return (
    <div className="animate-fade-in">
      <div className="page-header flex justify-between items-center">
        <div>
          <h1>Dataset Browser</h1>
          <p>View document-to-topic assignments and upload custom data.</p>
        </div>
        <div>
          <input 
            type="file" 
            accept=".csv" 
            ref={fileInputRef} 
            style={{ display: 'none' }} 
            onChange={handleFileUpload}
          />
          <button 
            className="btn btn-secondary" 
            onClick={() => fileInputRef.current?.click()}
            disabled={uploading}
          >
            {uploading ? 'Uploading...' : '📁 Upload Custom CSV'}
          </button>
        </div>
      </div>

      {error && <div className="toast error">❌ {error}</div>}

      {loading && !uploading && <LoadingSpinner />}

      {!loading && documents.length === 0 && (
        <div className="empty-state card">
          <div className="empty-icon">📂</div>
          <h3>No Data Available</h3>
          <p>Train the model first to see document assignments.</p>
        </div>
      )}

      {!loading && documents.length > 0 && (
        <div className="card-glass animate-slide-in">
          <div className="table-container">
            <table className="data-table">
              <thead>
                <tr>
                  <th width="8%">Doc ID</th>
                  <th width="15%">Topic</th>
                  <th width="10%">Cluster</th>
                  <th width="10%">Confidence</th>
                  <th width="57%">Snippet</th>
                </tr>
              </thead>
              <tbody>
                {documents.map((doc, idx) => {
                  const maxScore = Math.max(...doc.topic_scores);
                  return (
                    <tr key={idx}>
                      <td>#{doc.doc_id}</td>
                      <td>
                        <span className="badge" style={{ background: `var(--topic-${doc.dominant_topic % 10})`, color: '#fff' }}>
                          {doc.topic_name}
                        </span>
                      </td>
                      <td>{doc.cluster}</td>
                      <td>{(maxScore * 100).toFixed(1)}%</td>
                      <td>
                        {doc.category && <span className="badge badge-blue mb-2" style={{marginRight: '8px'}}>{doc.category}</span>}
                        {doc.text_snippet}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>

          <div className="pagination">
            <button 
              disabled={page === 0} 
              onClick={() => setPage(p => p - 1)}
            >
              Previous
            </button>
            <span className="page-info">
              Page {page + 1} of {Math.max(1, totalPages)}
            </span>
            <button 
              disabled={page >= totalPages - 1} 
              onClick={() => setPage(p => p + 1)}
            >
              Next
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dataset;
