import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import HomePage from './templates/HomePage';
import Navbar from './components/Navbar';
import WomensPage from './templates/WomensPage';
import MensPage from './templates/MensPage';
import AccessoriesPage from './templates/AccessoriesPage';
import ChildrensPage from './templates/ChildrensPage';
import ChatbotPage from './templates/ChatbotPage.jsx';
import SearchPage from './templates/SearchPage.jsx';



function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/women" element={<WomensPage />} />
        <Route path="/men" element={<MensPage />} />
        <Route path="/accessories" element={<AccessoriesPage />} />
        <Route path="/kids" element={<ChildrensPage />} />
        <Route path="/chatbot" element={<ChatbotPage />} />
        <Route path="/search" element={<SearchPage />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
