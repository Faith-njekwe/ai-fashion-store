import { Search, Heart, User } from 'lucide-react';
import { Link, useNavigate } from 'react-router-dom';
import { useState } from 'react';

const Navbar = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const navigate = useNavigate();

  const handleSearchKeyDown = (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      if (searchQuery.trim()) {
        navigate(`/search?q=${encodeURIComponent(searchQuery)}`);
      }
    }
  };

  return (
    <nav className="navbar navbar-expand-lg navbar-custom sticky-top">
      <div className="container-fluid">
        
        {/* Logo */}
        <Link className="navbar-brand mx-auto mx-lg-0" to="/">
          Faith's Boutique
        </Link>

        {/* Desktop Navigation */}
        <div className="collapse navbar-collapse justify-content-center">
          <ul className="navbar-nav">
            <li className="nav-item">
              <Link className="nav-link px-3 py-2" to="/women">Women</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link px-3 py-2" to="/men">Men</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link px-3 py-2" to="/kids">Kids</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link px-3 py-2" to="/accessories">Accessories</Link>
            </li>
          </ul>
        </div>

        {/* Search and Actions */}
        <div className="d-flex align-items-center">
          {/* Search Bar */}
          <div className="position-relative me-3 d-none d-sm-block">
            <Search 
              className="position-absolute top-50 translate-middle-y" 
              size={16} 
              color="#9ca3af"
              style={{ left: '10px' }}
            />
            <input
              type="search"
              placeholder="Search..."
              className="form-control search-input"
              style={{ width: '250px' }}
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyDown={handleSearchKeyDown}  // ✅ Pressing Enter triggers navigation
            />
          </div>

          {/* Wishlist */}
          <button className="btn btn-outline-light me-2" type="button">
            <Heart size={20} />
          </button>

          {/* User Account */}
          <button className="btn btn-outline-light" type="button">
            <User size={20} />
          </button>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;

