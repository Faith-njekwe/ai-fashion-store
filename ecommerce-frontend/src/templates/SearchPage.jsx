import { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import './Box.css';

function useQuery() {
  return new URLSearchParams(useLocation().search);
}

function SearchPage() {
  const queryParam = useQuery().get('q') || '';
  const [results, setResults] = useState([]);

  useEffect(() => {
    if (queryParam.trim()) {
      fetch(`http://localhost:8000/api/search/?q=${queryParam}`)
        .then((res) => res.json())
        .then((data) => setResults(data))
        .catch((err) => console.error("Search failed:", err));
    } else {
      setResults([]);
    }
  }, [queryParam]);

  return (
    <div className="product-container">
      <h1>Search Results for "{queryParam}"</h1>

      <div className="product-grid">
        {results.length > 0 ? (
          results.map((product) => (
            <div className="product-card" key={`${product.category}-${product.id}`}>
              <div className="product-name">{product.name}</div>
              <div className="product-price">€{product.price}</div>
              <div style={{ fontSize: '0.85rem', color: '#777' }}>
                {product.category}
              </div>
            </div>
          ))
        ) : (
          queryParam && <p>No products found for "{queryParam}"</p>
        )}
      </div>
    </div>
  );
}

export default SearchPage;
