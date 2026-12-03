import React, { useState } from 'react';
import { Sliders, BarChart3, LineChart as LineIcon, PieChart as PieIcon, Layers } from 'lucide-react';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, LineElement, PointElement, ArcElement, Title, Tooltip, Legend, Filler } from 'chart.js';
import { Bar, Line, Pie } from 'react-chartjs-2';
import { formatINR } from './Dashboard';

ChartJS.register(CategoryScale, LinearScale, BarElement, LineElement, PointElement, ArcElement, Title, Tooltip, Legend, Filler);

export default function CustomChartBuilder({ expenses, theme }) {
  // Axis Selection State
  const [xAxis, setXAxis] = useState('category'); // 'category', 'month', 'paymentMethod', 'dayOfWeek'
  const [yAxis, setYAxis] = useState('totalAmount'); // 'totalAmount', 'avgAmount', 'count'
  const [chartType, setChartType] = useState('bar'); // 'bar', 'line', 'pie'

  // Aggregation Logic
  const aggregateData = () => {
    const map = {};

    expenses.forEach(exp => {
      let xKey = 'Other';

      if (xAxis === 'category') {
        xKey = exp.category || 'Uncategorized';
      } else if (xAxis === 'month') {
        xKey = exp.date ? exp.date.substring(0, 7) : 'Unknown'; // YYYY-MM
      } else if (xAxis === 'paymentMethod') {
        xKey = exp.paymentMethod || 'Cash';
      } else if (xAxis === 'dayOfWeek') {
        if (exp.date) {
          const dayIndex = new Date(exp.date).getDay();
          const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
          xKey = days[dayIndex];
        }
      }

      if (!map[xKey]) {
        map[xKey] = { sum: 0, count: 0 };
      }
      map[xKey].sum += Number(exp.amount || 0);
      map[xKey].count += 1;
    });

    // Sort Keys
    let sortedKeys = Object.keys(map);
    if (xAxis === 'month') {
      sortedKeys.sort();
    } else if (xAxis === 'dayOfWeek') {
      const dayOrder = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
      sortedKeys.sort((a, b) => dayOrder.indexOf(a) - dayOrder.indexOf(b));
    } else {
      sortedKeys.sort((a, b) => map[b].sum - map[a].sum);
    }

    const labels = sortedKeys;
    const values = sortedKeys.map(k => {
      if (yAxis === 'totalAmount') return map[k].sum;
      if (yAxis === 'avgAmount') return map[k].count > 0 ? map[k].sum / map[k].count : 0;
      if (yAxis === 'count') return map[k].count;
      return map[k].sum;
    });

    return { labels, values };
  };

  const { labels, values } = aggregateData();

  const chartTextColor = theme === 'dark' ? '#94A3B8' : '#475569';
  const gridColor = theme === 'dark' ? 'rgba(255, 255, 255, 0.05)' : 'rgba(0, 0, 0, 0.05)';

  const colorsList = [
    '#10B981', '#6366F1', '#06B6D4', '#EC4899',
    '#F59E0B', '#8B5CF6', '#3B82F6', '#EF4444',
    '#14B8A6', '#F97316', '#84CC16', '#64748B'
  ];

  const yAxisLabel = yAxis === 'totalAmount' 
    ? 'Total Amount (₹)' 
    : yAxis === 'avgAmount' 
    ? 'Avg Amount per Transaction (₹)' 
    : 'Transaction Count';

  const chartData = {
    labels,
    datasets: [
      {
        label: yAxisLabel,
        data: values,
        backgroundColor: chartType === 'pie' ? colorsList : '#10B981',
        borderColor: chartType === 'line' ? '#10B981' : theme === 'dark' ? '#1E293B' : '#FFFFFF',
        borderWidth: 2,
        tension: 0.35,
        fill: chartType === 'line',
        pointBackgroundColor: '#10B981'
      }
    ]
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: chartType === 'pie' ? 'bottom' : 'top',
        labels: { color: chartTextColor, font: { family: 'Inter' } }
      },
      tooltip: {
        callbacks: {
          label: (context) => {
            const val = context.parsed.y !== undefined ? context.parsed.y : context.parsed;
            if (yAxis === 'count') return ` ${val} transactions`;
            return ` ₹${Number(val).toLocaleString('en-IN', { minimumFractionDigits: 2 })}`;
          }
        }
      }
    },
    scales: chartType !== 'pie' ? {
      x: { ticks: { color: chartTextColor, font: { size: 11 } }, grid: { display: false } },
      y: { ticks: { color: chartTextColor }, grid: { color: gridColor } }
    } : undefined
  };

  return (
    <div className="glass-card" style={{ borderLeft: '4px solid #6366F1' }}>
      
      {/* Header & Controls Bar */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem', marginBottom: '1.25rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <div style={{ background: 'rgba(99, 102, 241, 0.15)', padding: '0.45rem', borderRadius: '8px' }}>
            <Sliders size={20} color="#6366F1" />
          </div>
          <div>
            <h3 style={{ fontSize: '1.15rem', margin: 0, color: 'var(--text-main)' }}>Custom Interactive Graph Builder</h3>
            <span style={{ fontSize: '0.78rem', color: 'var(--text-muted)' }}>Choose custom X-Axis dimension & Y-Axis metrics</span>
          </div>
        </div>

        {/* Dropdown Pickers */}
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.75rem', alignItems: 'center' }}>
          
          {/* X-Axis Selector */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
            <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', fontWeight: 600 }}>X-Axis:</span>
            <select 
              className="input" 
              style={{ padding: '0.35rem 0.6rem', fontSize: '0.82rem', fontWeight: 600 }}
              value={xAxis}
              onChange={e => setXAxis(e.target.value)}
            >
              <option value="category">Category / Topic</option>
              <option value="month">Month Timeline (YYYY-MM)</option>
              <option value="paymentMethod">Payment Method</option>
              <option value="dayOfWeek">Day of Week</option>
            </select>
          </div>

          {/* Y-Axis Selector */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
            <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', fontWeight: 600 }}>Y-Axis:</span>
            <select 
              className="input" 
              style={{ padding: '0.35rem 0.6rem', fontSize: '0.82rem', fontWeight: 600 }}
              value={yAxis}
              onChange={e => setYAxis(e.target.value)}
            >
              <option value="totalAmount">Total Spent (₹)</option>
              <option value="avgAmount">Average Expense Amount (₹)</option>
              <option value="count">Transaction Count</option>
            </select>
          </div>

          {/* Chart Type Selector */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
            <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', fontWeight: 600 }}>Chart Type:</span>
            <div style={{ display: 'flex', gap: '0.25rem' }}>
              <button 
                type="button" 
                onClick={() => setChartType('bar')} 
                className={`btn ${chartType === 'bar' ? 'btn-primary' : 'btn-secondary'} btn-sm`}
                style={{ padding: '0.3rem 0.5rem' }}
                title="Bar Chart"
              >
                <BarChart3 size={15} />
              </button>

              <button 
                type="button" 
                onClick={() => setChartType('line')} 
                className={`btn ${chartType === 'line' ? 'btn-primary' : 'btn-secondary'} btn-sm`}
                style={{ padding: '0.3rem 0.5rem' }}
                title="Line Chart"
              >
                <LineIcon size={15} />
              </button>

              <button 
                type="button" 
                onClick={() => setChartType('pie')} 
                className={`btn ${chartType === 'pie' ? 'btn-primary' : 'btn-secondary'} btn-sm`}
                style={{ padding: '0.3rem 0.5rem' }}
                title="Pie Chart"
              >
                <PieIcon size={15} />
              </button>
            </div>
          </div>

        </div>
      </div>

      {/* Render Selected Chart */}
      <div style={{ height: '320px', width: '100%', position: 'relative' }}>
        {labels.length > 0 ? (
          chartType === 'bar' ? (
            <Bar data={chartData} options={chartOptions} />
          ) : chartType === 'line' ? (
            <Line data={chartData} options={chartOptions} />
          ) : (
            <Pie data={chartData} options={chartOptions} />
          )
        ) : (
          <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', color: 'var(--text-muted)' }}>
            No expense data available for the selected dimensions.
          </div>
        )}
      </div>

    </div>
  );
}
