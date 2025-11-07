import React from 'react';
import OcrDashboard from './components/OcrDashboard';
export default function App(){
  return (
    <div className='p-4'>
      <h1 className='text-xl font-bold'>tax-auto v6 — OCR Dashboard & e-Tax Tool</h1>
      <p className='text-sm text-gray-600'>Accessible UI with dark mode and vertical writing toggle (skeleton).</p>
      <OcrDashboard data={{tesseract:85, vision:95}} />
    </div>
  );
}
