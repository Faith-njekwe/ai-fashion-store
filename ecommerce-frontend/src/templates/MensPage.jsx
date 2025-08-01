import { useEffect, useState } from 'react';
import './Box.css';

function MenPage() {
  const [products, setProducts] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/api/men-products/")
      .then(res => res.json())
      .then(data => setProducts(data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="product-container">
      <h1>Men's Products</h1>
      <div className="product-grid">
        {products.map(product => (
          <div className="product-card" key={product.id}>
            <div className="product-name">{product.name}</div>
            <div className="product-price">€{product.price}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default MenPage;
