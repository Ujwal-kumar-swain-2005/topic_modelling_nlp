import React from 'react';

const LoadingSpinner = ({ text = "Loading..." }) => {
  return (
    <div style={{ textAlign: 'center', padding: '40px' }} className="animate-fade-in">
      <div style={{
        width: '48px', height: '48px',
        border: '4px solid var(--border)',
        borderTopColor: 'var(--accent-primary)',
        borderRadius: '50%',
        margin: '0 auto 16px',
        animation: 'spin 1s linear infinite'
      }} />
      <p style={{ color: 'var(--text-secondary)', fontWeight: 500 }}>{text}</p>
    </div>
  );
};

export default LoadingSpinner;
