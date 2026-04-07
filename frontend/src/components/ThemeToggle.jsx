import React from 'react';

const ThemeToggle = ({ theme, toggleTheme }) => {
  return (
    <button 
      onClick={toggleTheme}
      className={`btn ${theme === 'dark' ? 'btn-outline' : 'btn-secondary'} w-full items-center`}
    >
      <span style={{ fontSize: '1.2rem', marginRight: '8px' }}>
        {theme === 'dark' ? '☀️' : '🌙'}
      </span>
      {theme === 'dark' ? 'Light Mode' : 'Dark Mode'}
    </button>
  );
};

export default ThemeToggle;
