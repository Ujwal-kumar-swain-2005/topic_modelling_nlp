import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, Tooltip as RechartsTooltip, ResponsiveContainer, ScatterChart, Scatter, ZAxis, Cell } from 'recharts';
import { api } from '../api';
import LoadingSpinner from '../components/LoadingSpinner';

const Visualization = () => {
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('lsa'); // lsa, nmf, cluster
  const [data, setData] = useState(null);
  const [tsneData, setTsneData] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [topicsRes, tsneRes] = await Promise.all([
        api.getTopics(),
        api.getTsneData().catch(() => ({ data: [] }))
      ]);
      setData(topicsRes);
      setTsneData(tsneRes.data || []);
      setError(null);
    } catch (err) {
      setError('Failed to fetch visualization data. Make sure the model is trained.');
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <LoadingSpinner />;
  if (error) return <div className="toast error">❌ {error}</div>;
  if (!data) return <div className="empty-state">No data available</div>;

  const topics = activeTab === 'lsa' ? data.lsa_topics : data.nmf_topics;

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div style={{ background: 'var(--bg-card)', padding: '10px', border: '1px solid var(--border)', borderRadius: '8px', zIndex: 1000}}>
          <p style={{ margin: 0, fontWeight: 'bold' }}>{label}</p>
          <p style={{ margin: 0, color: 'var(--accent-primary)' }}>Weight: {payload[0].value.toFixed(4)}</p>
        </div>
      );
    }
    return null;
  };

  return (
    <div className="animate-fade-in">
      <div className="page-header">
        <h1>Visualizations</h1>
        <p>Explore topic keyword distributions and document clusters.</p>
      </div>

      <div className="tabs">
        <button className={`tab ${activeTab === 'lsa' ? 'active' : ''}`} onClick={() => setActiveTab('lsa')}>LSA Topics</button>
        <button className={`tab ${activeTab === 'nmf' ? 'active' : ''}`} onClick={() => setActiveTab('nmf')}>NMF Topics</button>
        <button className={`tab ${activeTab === 'cluster' ? 'active' : ''}`} onClick={() => setActiveTab('cluster')}>Document Clusters</button>
      </div>

      {(activeTab === 'lsa' || activeTab === 'nmf') && (
        <div className="grid-2">
          {topics?.map(topic => (
            <div key={topic.id} className="chart-container animate-scale-in">
              <h3>{topic.name}</h3>
              <div style={{ height: '300px' }}>
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={topic.words} layout="vertical" margin={{ top: 5, right: 30, left: 40, bottom: 5 }}>
                    <XAxis type="number" hide />
                    <YAxis dataKey="word" type="category" width={80} tick={{fill: 'var(--text-secondary)', fontSize: 12}} />
                    <RechartsTooltip content={<CustomTooltip />} />
                    <Bar dataKey="weight" fill={`var(--topic-${topic.id % 10})`} radius={[0, 4, 4, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          ))}
        </div>
      )}

      {activeTab === 'cluster' && (
        <div className="chart-container animate-scale-in" style={{ height: '600px' }}>
          <h3>t-SNE Document Clusters</h3>
          {tsneData.length > 0 ? (
            <ResponsiveContainer width="100%" height="100%">
              <ScatterChart margin={{ top: 20, right: 20, bottom: 20, left: 20 }}>
                <XAxis type="number" dataKey="x" name="t-SNE X" hide />
                <YAxis type="number" dataKey="y" name="t-SNE Y" hide />
                <ZAxis type="number" range={[50, 50]} />
                <RechartsTooltip 
                  cursor={{strokeDasharray: '3 3'}}
                  content={({ active, payload }) => {
                    if (active && payload && payload.length) {
                      const data = payload[0].payload;
                      return (
                        <div style={{ background: 'var(--bg-card)', padding: '10px', border: '1px solid var(--border)', borderRadius: '8px'}}>
                          <p style={{ margin: 0, fontWeight: 'bold' }}>Doc ID: {data.doc_id}</p>
                          <p style={{ margin: 0, color: `var(--topic-${data.cluster % 10})` }}>Cluster: {data.cluster}</p>
                        </div>
                      );
                    }
                    return null;
                  }}
                />
                {[...Array(data.num_topics || 6).keys()].map(clusterId => (
                  <Scatter 
                    key={clusterId}
                    name={`Cluster ${clusterId}`} 
                    data={tsneData.filter(d => d.cluster === clusterId)} 
                    fill={`var(--topic-${clusterId % 10})`} 
                    opacity={0.7}
                  />
                ))}
              </ScatterChart>
            </ResponsiveContainer>
          ) : (
            <div className="empty-state">No cluster data available</div>
          )}
        </div>
      )}
    </div>
  );
};

export default Visualization;
