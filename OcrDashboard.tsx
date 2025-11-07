import React from 'react';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar } from 'react-chartjs-2';
ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);
export default function OcrDashboard({data}:{data:any}){
  const chartData = { labels: ['Tesseract','Vision'], datasets:[{label:'Accuracy (%)', data:[data?.tesseract||0, data?.vision||0]}] };
  return (<div className='mt-4'><h3 className='font-medium'>OCR 比較ダッシュボード</h3><div style={{maxWidth:600}}><Bar data={chartData} /></div></div>);
}
