import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [petStatus, setPetStatus] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchPetStatus();
    const interval = setInterval(fetchPetStatus, 5000); // 每5秒更新一次
    return () => clearInterval(interval);
  }, []);

  const fetchPetStatus = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/pet/status');
      const data = await response.json();
      setPetStatus(data);
      setLoading(false);
    } catch (err) {
      setError(err.message);
      setLoading(false);
    }
  };

  if (loading) return <div className="loading">加载中...</div>;
  if (error) return <div className="error">错误: {error}</div>;

  return (
    <div className="app">
      <header className="header">
        <h1>🐾 MomaPet - AI 宠物监控</h1>
      </header>

      <main className="main">
        {petStatus && (
          <div className="pet-card">
            <div className="pet-info">
              <h2>{petStatus.pet_name}</h2>
              <p className="pet-type">{petStatus.pet_type}</p>
            </div>

            <div className="status-grid">
              <div className="status-item">
                <label>当前活动</label>
                <p className="activity">{petStatus.current_activity}</p>
              </div>

              <div className="status-item">
                <label>发出声音</label>
                <p className="sound">{petStatus.current_sound}</p>
              </div>

              <div className="status-item">
                <label>情绪状态</label>
                <p className="mood">{petStatus.mood}</p>
              </div>

              <div className="status-item">
                <label>更新时间</label>
                <p className="timestamp">
                  {new Date(petStatus.timestamp).toLocaleTimeString('zh-CN')}
                </p>
              </div>
            </div>

            <div className="actions">
              <button onClick={fetchPetStatus} className="btn-refresh">
                🔄 刷新
              </button>
              <button className="btn-report">📊 查看报告</button>
              <button className="btn-settings">⚙️ 设置</button>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
