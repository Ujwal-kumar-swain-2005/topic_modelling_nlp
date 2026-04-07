import React from 'react';

const TopicCard = ({ topic, isNMF = false }) => {
  const words = topic.words || [];
  
  return (
    <div className="card">
      <div className="flex justify-between items-center mb-4">
        <h3 style={{ fontSize: '1.25rem', fontWeight: 700, margin: 0 }}>
          {topic.name}
          {isNMF && <span className="badge badge-blue" style={{ marginLeft: '10px' }}>NMF</span>}
        </h3>
        {topic.variance && (
          <span className="badge badge-purple">
            Var: {(topic.variance * 100).toFixed(1)}%
          </span>
        )}
      </div>
      
      <div className="keyword-tags">
        {words.map((w, idx) => (
          <span key={idx} className="keyword-tag" title={`Weight: ${w.weight.toFixed(4)}`}>
            {w.word}
          </span>
        ))}
      </div>
    </div>
  );
};

export default TopicCard;
