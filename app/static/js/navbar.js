document.addEventListener('DOMContentLoaded', function() {
    const navbar = document.querySelector('.navbar-premium');
    
    // Scroll effect
    window.addEventListener('scroll', function() {
      if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
      } else {
        navbar.classList.remove('scrolled');
      }
    });
  
    // Mobile menu toggle
    const navbarToggler = document.querySelector('.navbar-toggler-premium');
    const navbarCollapse = document.querySelector('.navbar-collapse-premium');
    
    if (navbarToggler) {
      navbarToggler.addEventListener('click', function() {
        navbarCollapse.classList.toggle('show');
      });
    }
  
    // Close mobile menu when clicking links
    const navLinks = document.querySelectorAll('.nav-link-premium');
    navLinks.forEach(link => {
      link.addEventListener('click', () => {
        navbarCollapse.classList.remove('show');
      });
    });
  });