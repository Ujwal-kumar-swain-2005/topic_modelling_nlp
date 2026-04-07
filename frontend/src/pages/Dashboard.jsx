import React, { useState, useEffect } from 'react';
import { api } from '../api';
import TopicCard from '../components/TopicCard';
import LoadingSpinner from '../components/LoadingSpinner';

const Dashboard = () => {
  const [loading, setLoading] = useState(false);
  const [training, setTraining] = useState(false);
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);
  const [showToast, setShowToast] = useState(false);

  useEffect(() => {
    fetchTopics();
  }, []);

  const fetchTopics = async () => {
    try {
      setLoading(true);
      const res = await api.getTopics();
      setData(res);
      setError(null);
    } catch (err) {
      if (err.response && err.response.status === 404) {
        // Model not trained yet
        setData(null);
      } else {
        setError('Failed to fetch topics');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleTrain = async () => {
    try {
      setTraining(true);
      setError(null);
      const res = await api.train({ num_topics: 6, max_features: 5000 });
      setData({
        lsa_topics: res.lsa_topics,
        nmf_topics: res.nmf_topics,
        explained_variance: res.explained_variance,
        num_topics: res.results.num_topics
      });
      setShowToast(true);
      setTimeout(() => setShowToast(false), 3000);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to train model');
    } finally {
      setTraining(false);
    }
  };

  return (
    <div className="animate-fade-in">
      <div className="page-header flex justify-between items-center">
        <div>
          <h1>Dashboard</h1>
          <p>Overview of Latent Semantic Analysis (LSA) model performance.</p>
        </div>
        <button 
          className="btn btn-primary btn-lg" 
          onClick={handleTrain}
          disabled={training}
        >
          {training ? 'Training...' : 'Train Model'}
        </button>
      </div>

      {showToast && (
        <div className="toast success">
          <span style={{ fontSize: '1.2rem' }}>✅</span> Model trained successfully!
        </div>
      )}

      {error && (
        <div className="toast error">
          <span style={{ fontSize: '1.2rem' }}>❌</span> {error}
        </div>
      )}

      {training && <LoadingSpinner text="Training LSA & NMF models on 12,000 documents. This may take a minute..." />}

      {!training && loading && <LoadingSpinner />}

      {!training && !loading && !data && (
        <div className="empty-state card">
          <div className="empty-icon">🧠</div>
          <h3>Model Not Trained</h3>
          <p>The LSA topic model has not been trained yet. Click the "Train Model" button to generate topics.</p>
        </div>
      )}

      {!training && !loading && data && (
        <>
          <div className="section-title">
            <span className="icon">📊</span> Metrics Overview
          </div>
          <div className="metrics-grid">
            <div className="metric-card">
              <div className="metric-label">Topics Extracted</div>
              <div className="metric-value">{data.num_topics}</div>
              <div className="metric-sub">Across vocabulary</div>
            </div>
            <div className="metric-card">
              <div className="metric-label">Explained Variance</div>
              <div className="metric-value">{data.explained_variance?.total_variance_explained || '0%'}</div>
              <div className="metric-sub">Cumulative variance</div>
            </div>
          </div>

          <div className="section-title">
            <span className="icon">📑</span> Extracted Topics (LSA)
          </div>
          <div className="topics-grid">
            {data.lsa_topics?.map(topic => (
              <TopicCard key={topic.id} topic={topic} />
            ))}
          </div>
        </>
      )}
    </div>
  );
};

export default Dashboard;
