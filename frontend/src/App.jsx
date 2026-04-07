import React, { useState, useEffect } from 'react';
import { Routes, Route, NavLink } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import Visualization from './pages/Visualization';
import Predict from './pages/Predict';
import Dataset from './pages/Dataset';
import ThemeToggle from './components/ThemeToggle';

function App() {
  const [theme, setTheme] = useState('dark');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prev => prev === 'light' ? 'dark' : 'light');
  };

  return (
    <div className="app-layout">
      {/* Sidebar Navigation */}
      <aside style={{
        width: '260px',
        background: 'var(--bg-sidebar)',
        borderRight: '1px solid var(--border)',
        position: 'fixed',
        height: '100vh',
        padding: '24px',
        display: 'flex',
        flexDirection: 'column'
      }}>
        <div style={{ marginBottom: '40px', display: 'flex', alignItems: 'center', gap: '10px' }}>
          <div style={{
            width: '40px', height: '40px', borderRadius: '10px',
            background: 'var(--accent-gradient)',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            color: 'white', fontWeight: 'bold', fontSize: '20px'
          }}>L</div>
          <h2 style={{ fontSize: '1.25rem', fontWeight: 800, margin: 0 }}>LSA Topic Modeler</h2>
        </div>

        <nav style={{ display: 'flex', flexDirection: 'column', gap: '8px', flex: 1 }}>
          <NavLink to="/" className={({isActive}) => `btn ${isActive ? 'btn-primary' : 'btn-outline'} w-full justify-between`} style={{justifyContent: 'flex-start', border: 'none'}}>
            <span style={{ fontSize: '1.2rem', marginRight: '8px' }}>📊</span> Dashboard
          </NavLink>
          <NavLink to="/visualize" className={({isActive}) => `btn ${isActive ? 'btn-primary' : 'btn-outline'} w-full justify-between`} style={{justifyContent: 'flex-start', border: 'none'}}>
            <span style={{ fontSize: '1.2rem', marginRight: '8px' }}>📈</span> Visualization
          </NavLink>
          <NavLink to="/predict" className={({isActive}) => `btn ${isActive ? 'btn-primary' : 'btn-outline'} w-full justify-between`} style={{justifyContent: 'flex-start', border: 'none'}}>
            <span style={{ fontSize: '1.2rem', marginRight: '8px' }}>🔮</span> Predict Topic
          </NavLink>
          <NavLink to="/dataset" className={({isActive}) => `btn ${isActive ? 'btn-primary' : 'btn-outline'} w-full justify-between`} style={{justifyContent: 'flex-start', border: 'none'}}>
            <span style={{ fontSize: '1.2rem', marginRight: '8px' }}>📁</span> Dataset
          </NavLink>
        </nav>

        <div style={{ marginTop: 'auto', paddingTop: '24px', borderTop: '1px solid var(--border)' }}>
          <ThemeToggle theme={theme} toggleTheme={toggleTheme} />
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/visualize" element={<Visualization />} />
          <Route path="/predict" element={<Predict />} />
          <Route path="/dataset" element={<Dataset />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
