"use client";

import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import Link from "next/link";

interface NavbarProps {
  onRegisterClick: () => void;
}

const navLinks = [
  { label: "Overview", href: "/#overview" },
  { label: "Europe Tower", href: "/europe-tower" },
  { label: "Europe Center", href: "/europe-center" },
  { label: "Location", href: "/location" },
  { label: "Contact", href: "/contact" },
];

export default function Navbar({ onRegisterClick }: NavbarProps) {
  const [scrolled, setScrolled] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 60);
    };
    window.addEventListener("scroll", handleScroll, { passive: true });
    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  useEffect(() => {
    if (menuOpen) {
      document.body.style.overflow = "hidden";
    } else {
      document.body.style.overflow = "";
    }
    return () => {
      document.body.style.overflow = "";
    };
  }, [menuOpen]);

  return (
    <>
      <motion.nav
        initial={{ backgroundColor: "rgba(13,13,13,0)" }}
        animate={{
          backgroundColor: scrolled
            ? "rgba(13,13,13,0.98)"
            : "rgba(13,13,13,0)",
          borderBottomColor: scrolled
            ? "rgba(201,168,76,0.15)"
            : "rgba(201,168,76,0)",
        }}
        transition={{ duration: 0.4, ease: "easeInOut" }}
        className="fixed top-0 left-0 right-0 z-50 border-b"
        style={{ backdropFilter: scrolled ? "blur(12px)" : "none" }}
      >
        <div className="max-w-screen-xl mx-auto px-6 lg:px-12 flex items-center justify-between h-16 lg:h-20">
          {/* Logo */}
          <Link
            href="/"
            className="font-cormorant text-xl lg:text-2xl font-light tracking-[0.2em] text-es-cream hover:text-es-gold transition-colors duration-300 uppercase no-underline"
          >
            Europe Square
          </Link>

          {/* Desktop Nav Links */}
          <div className="hidden lg:flex items-center gap-10">
            {navLinks.map((link) => (
              <Link
                key={link.label}
                href={link.href}
                className="font-inter text-xs font-light tracking-[0.15em] uppercase text-es-stone hover:text-es-cream transition-colors duration-300"
              >
                {link.label}
              </Link>
            ))}
          </div>

          {/* Desktop CTA */}
          <div className="hidden lg:block">
            <button
              onClick={onRegisterClick}
              className="font-inter text-xs font-medium tracking-[0.2em] uppercase text-es-black bg-es-gold hover:bg-es-gold-dark px-6 py-3 transition-colors duration-300"
            >
              Register Interest
            </button>
          </div>

          {/* Mobile Hamburger */}
          <button
            onClick={() => setMenuOpen(!menuOpen)}
            className="lg:hidden flex flex-col justify-center items-center w-8 h-8 gap-[6px]"
            aria-label="Toggle menu"
          >
            <motion.span
              animate={menuOpen ? { rotate: 45, y: 7 } : { rotate: 0, y: 0 }}
              transition={{ duration: 0.3 }}
              className="block w-6 h-[1px] bg-es-cream origin-center"
            />
            <motion.span
              animate={menuOpen ? { opacity: 0 } : { opacity: 1 }}
              transition={{ duration: 0.2 }}
              className="block w-6 h-[1px] bg-es-cream"
            />
            <motion.span
              animate={
                menuOpen ? { rotate: -45, y: -7 } : { rotate: 0, y: 0 }
              }
              transition={{ duration: 0.3 }}
              className="block w-6 h-[1px] bg-es-cream origin-center"
            />
          </button>
        </div>
      </motion.nav>

      {/* Mobile Full-Screen Menu */}
      <AnimatePresence>
        {menuOpen && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.4 }}
            className="fixed inset-0 z-40 bg-es-black flex flex-col"
          >
            <div className="flex-1 flex flex-col justify-center items-center gap-10 px-8">
              {navLinks.map((link, i) => (
                <motion.div
                  key={link.label}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: 20 }}
                  transition={{ duration: 0.3, delay: i * 0.08 }}
                >
                  <Link
                    href={link.href}
                    onClick={() => setMenuOpen(false)}
                    className="font-cormorant text-4xl font-light tracking-widest text-es-cream hover:text-es-gold transition-colors duration-300 block text-center uppercase"
                  >
                    {link.label}
                  </Link>
                </motion.div>
              ))}

              <motion.button
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: 20 }}
                transition={{ duration: 0.3, delay: navLinks.length * 0.08 }}
                onClick={() => {
                  setMenuOpen(false);
                  onRegisterClick();
                }}
                className="mt-6 font-inter text-xs font-medium tracking-[0.2em] uppercase text-es-black bg-es-gold hover:bg-es-gold-dark px-10 py-4 transition-colors duration-300"
              >
                Register Interest
              </motion.button>
            </div>

            <div className="pb-10 text-center">
              <p className="font-inter text-xs tracking-[0.15em] uppercase text-es-stone">
                Marijin Dvor · Sarajevo
              </p>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
