import { ShoppingBag, Star, Truck, Shield } from 'lucide-react';
import React from 'react';
import { Link } from 'react-router-dom';

const Hero = () => {
  const features = [
    {
      icon: <ShoppingBag className="feature-icon" />,
      title: "Curated Collections",
      description: "Hand-picked fashion pieces for every occasion"
    },
    {
      icon: <Star className="feature-icon" />,
      title: "Quality Guaranteed",
      description: "Premium materials and exceptional craftsmanship"
    },
    {
      icon: <Truck className="feature-icon" />,
      title: "Fast Delivery",
      description: "Free shipping on orders over $50"
    },
    {
      icon: <Shield className="feature-icon" />,
      title: "Secure Shopping",
      description: "Safe and secure checkout process"
    }
  ];

  return (
    <div style={{ backgroundColor: '#ffffff' }}>
      {/* Hero Section */}
      <div className="hero-section">
        <div className="container">
          <div className="row">
            <div className="col-12 text-center">
              <h1 className="hero-title">
                Welcome to{' '}
                <span className="hero-brand">Faith's boutique</span>
              </h1>
              <p className="hero-subtitle mx-auto" style={{ maxWidth: '800px' }}>
                Discover your perfect style with our carefully curated collection of fashion-forward pieces.
                From casual everyday wear to elegant evening attire, we have something for every moment.
              </p>
              <br />
              <br />
              <br />
              <Link to="/chatbot" className="btn_1">
                Chat with Your Stylist
              </Link>
            </div>
            {/*<Link to="/shop" className="btn btn-primary-custom"> */}
          </div>
        </div>
      </div>

      {/* Features Section */}
      <div className="features-section">
        <div className="container py-5">
          <div className="row g-4">
            {features.map((feature, index) => (
              <div key={index} className="col-12 col-md-6 col-lg-3">
                <div className="feature-card text-center h-100">
                  <div className="d-flex justify-content-center mb-3">
                    {feature.icon}
                  </div>
                  <h3 className="h5 fw-semibold mb-2" style={{ color: '#1f2937' }}>
                    {feature.title}
                  </h3>
                  <p className="mb-0" style={{ color: '#6b7280' }}>
                    {feature.description}
                  </p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Newsletter Section */}
      <div className="container py-5">
        <div className="row">
          <div className="col-12">
            <div className="newsletter-section">
              <h2 className="h3 fw-bold mb-4" style={{ color: '#1f2937' }}>
                Stay in Style
              </h2>
              <p className="mb-4 mx-auto" style={{ maxWidth: '600px', color: '#6b7280' }}>
                Subscribe to our newsletter and be the first to know about new arrivals, exclusive deals, and fashion tips.
              </p>
              <div className="d-flex flex-column flex-sm-row gap-3 justify-content-center" style={{ maxWidth: '400px', margin: '0 auto' }}>
                <input
                  type="email"
                  placeholder="Enter your email"
                  className="form-control"
                  style={{ borderRadius: '0.5rem' }}
                />
                <button className="btn_1">
                  Subscribe
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Hero;
