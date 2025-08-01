import { useEffect, useState } from 'react';
import './Box.css';

function AccessoriesPage() {
  const [products, setProducts] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/api/accessories/")
      .then(res => res.json())
      .then(data => setProducts(data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="product-container">
      <h1>Accessories</h1>
      <div className="product-grid">
        {products.map(product => (
          <div className="product-card" key={product.id}>
            {/* Only render image if product.image exists */}
            {product.image && (
              <img
                src={product.image}
                alt={product.name}
                className="product-image"
                onError={(e) => {
                  // Hide image if broken
                  e.target.style.display = 'none';
                }}
              />
            )}
            <div className="product-name">{product.name}</div>
            <div className="product-price">€{product.price}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default AccessoriesPage;