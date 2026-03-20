"use client";

import { useState } from "react";
import Link from "next/link";

const footerLinks = {
  Development: [
    { label: "Europe Tower", href: "/europe-tower" },
    { label: "Europe Center", href: "/europe-center" },
    { label: "Location", href: "/location" },
  ],
  Company: [
    { label: "About", href: "/contact" },
    { label: "Contact", href: "/contact" },
    { label: "Careers", href: "/contact" },
  ],
  Legal: [
    { label: "Privacy Policy", href: "/contact" },
    { label: "Cookie Policy", href: "/contact" },
  ],
};

function InstagramIcon() {
  return (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
      <rect x="2" y="2" width="20" height="20" rx="5" ry="5" />
      <circle cx="12" cy="12" r="4" />
      <circle cx="17.5" cy="6.5" r="0.5" fill="currentColor" stroke="none" />
    </svg>
  );
}

function LinkedInIcon() {
  return (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
      <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z" />
      <rect x="2" y="9" width="4" height="12" />
      <circle cx="4" cy="4" r="2" />
    </svg>
  );
}

function FacebookIcon() {
  return (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
      <path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z" />
    </svg>
  );
}

export default function Footer() {
  const [email, setEmail] = useState("");
  const [subscribed, setSubscribed] = useState(false);

  const handleSubscribe = (e: React.FormEvent) => {
    e.preventDefault();
    if (email) {
      setSubscribed(true);
      setEmail("");
    }
  };

  return (
    <footer className="bg-[#080808] border-t border-es-gold/10">
      {/* Main footer content */}
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12 py-16 lg:py-24">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-8">
          {/* Brand column */}
          <div className="lg:col-span-4">
            <Link
              href="/"
              className="font-cormorant text-2xl font-light tracking-[0.2em] text-es-cream uppercase block mb-4"
            >
              Europe Square
            </Link>
            <p className="font-inter text-xs font-light text-es-stone mb-8 leading-relaxed max-w-xs">
              A landmark mixed-use development in Marijin Dvor, Sarajevo.
              Twenty-two floors of premium residences above a premier retail
              quarter — a new address for the city.
            </p>

            {/* Social icons */}
            <div className="flex items-center gap-5">
              {[
                { icon: <InstagramIcon />, href: "#", label: "Instagram" },
                { icon: <LinkedInIcon />, href: "#", label: "LinkedIn" },
                { icon: <FacebookIcon />, href: "#", label: "Facebook" },
              ].map(({ icon, href, label }) => (
                <a
                  key={label}
                  href={href}
                  aria-label={label}
                  className="text-es-stone hover:text-es-gold transition-colors duration-300"
                >
                  {icon}
                </a>
              ))}
            </div>
          </div>

          {/* Link columns */}
          <div className="lg:col-span-5 grid grid-cols-3 gap-8">
            {Object.entries(footerLinks).map(([group, links]) => (
              <div key={group}>
                <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-5">
                  {group}
                </p>
                <ul className="space-y-3">
                  {links.map((link) => (
                    <li key={link.label}>
                      <Link
                        href={link.href}
                        className="font-inter text-xs font-light text-es-stone/70 hover:text-es-cream transition-colors duration-200"
                      >
                        {link.label}
                      </Link>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>

          {/* Newsletter */}
          <div className="lg:col-span-3">
            <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-5">
              Stay Informed
            </p>
            <p className="font-inter text-xs font-light text-es-stone/70 leading-relaxed mb-5">
              Receive development updates, launch announcements, and availability
              notices directly.
            </p>
            {subscribed ? (
              <p className="font-inter text-xs text-es-gold tracking-wide">
                Thank you for subscribing.
              </p>
            ) : (
              <form onSubmit={handleSubscribe} className="flex">
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="your@email.com"
                  required
                  className="flex-1 bg-transparent border border-es-stone/20 text-es-cream font-inter text-xs px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/30 min-w-0"
                />
                <button
                  type="submit"
                  className="font-inter text-[10px] tracking-[0.18em] uppercase bg-es-gold text-es-black hover:bg-es-gold-dark px-5 py-3 flex-shrink-0 transition-colors duration-300"
                >
                  Subscribe
                </button>
              </form>
            )}
          </div>
        </div>
      </div>

      {/* Bottom bar */}
      <div className="border-t border-es-gold/8">
        <div className="max-w-screen-xl mx-auto px-6 lg:px-12 py-6 flex flex-col sm:flex-row justify-between items-center gap-4">
          <p className="font-inter text-[10px] text-es-stone/50 tracking-wide">
            © 2025 Europe Square. Developed by Bosana Holdings. All rights reserved.
          </p>
          <p className="font-inter text-[10px] text-es-stone/30 tracking-wide">
            Marijin Dvor · Sarajevo · Bosnia & Herzegovina
          </p>
        </div>
      </div>
    </footer>
  );
}
