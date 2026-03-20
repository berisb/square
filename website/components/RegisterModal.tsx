"use client";

import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";

interface RegisterModalProps {
  isOpen: boolean;
  onClose: () => void;
}

const interestOptions = [
  "Residential Apartment",
  "Retail Space",
  "Investment Enquiry",
  "General",
];

interface FormState {
  firstName: string;
  lastName: string;
  email: string;
  phone: string;
  interest: string;
}

export default function RegisterModal({ isOpen, onClose }: RegisterModalProps) {
  const [form, setForm] = useState<FormState>({
    firstName: "",
    lastName: "",
    email: "",
    phone: "",
    interest: "",
  });
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);

  // Close on Escape
  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    if (isOpen) document.addEventListener("keydown", handleKey);
    return () => document.removeEventListener("keydown", handleKey);
  }, [isOpen, onClose]);

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    // Simulate API call
    setTimeout(() => {
      setLoading(false);
      setSubmitted(true);
    }, 1200);
  };

  const handleClose = () => {
    onClose();
    setTimeout(() => {
      setSubmitted(false);
      setForm({ firstName: "", lastName: "", email: "", phone: "", interest: "" });
    }, 400);
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          {/* Backdrop */}
          <motion.div
            key="backdrop"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.35 }}
            className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm"
            onClick={handleClose}
          />

          {/* Modal */}
          <motion.div
            key="modal"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            transition={{ duration: 0.35, ease: [0.25, 0.1, 0.25, 1] }}
            className="fixed inset-0 z-50 flex items-center justify-center p-4 pointer-events-none"
          >
            <div
              className="bg-[#111111] border border-es-gold/20 p-8 lg:p-12 w-full max-w-lg pointer-events-auto relative max-h-[90vh] overflow-y-auto"
              onClick={(e) => e.stopPropagation()}
            >
              {/* Close */}
              <button
                onClick={handleClose}
                className="absolute top-6 right-6 font-inter text-xs tracking-[0.15em] uppercase text-es-stone hover:text-es-cream transition-colors duration-200"
                aria-label="Close"
              >
                Close ×
              </button>

              {!submitted ? (
                <>
                  {/* Header */}
                  <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
                    Register Interest
                  </p>
                  <h2 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-2 leading-tight">
                    Europe Square
                  </h2>
                  <p className="font-inter text-xs font-light text-es-stone mb-10">
                    A member of our team will be in touch within two business days.
                  </p>

                  {/* Form */}
                  <div onSubmit={handleSubmit} className="space-y-5">
                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                          First Name *
                        </label>
                        <input
                          name="firstName"
                          value={form.firstName}
                          onChange={handleChange}
                          required
                          className="w-full bg-transparent border border-es-stone/25 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/40"
                          placeholder="First name"
                        />
                      </div>
                      <div>
                        <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                          Last Name *
                        </label>
                        <input
                          name="lastName"
                          value={form.lastName}
                          onChange={handleChange}
                          required
                          className="w-full bg-transparent border border-es-stone/25 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/40"
                          placeholder="Last name"
                        />
                      </div>
                    </div>

                    <div>
                      <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                        Email Address *
                      </label>
                      <input
                        type="email"
                        name="email"
                        value={form.email}
                        onChange={handleChange}
                        required
                        className="w-full bg-transparent border border-es-stone/25 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/40"
                        placeholder="your@email.com"
                      />
                    </div>

                    <div>
                      <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                        Phone Number
                      </label>
                      <input
                        type="tel"
                        name="phone"
                        value={form.phone}
                        onChange={handleChange}
                        className="w-full bg-transparent border border-es-stone/25 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/40"
                        placeholder="+387 ..."
                      />
                    </div>

                    <div>
                      <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                        I am Interested In *
                      </label>
                      <div className="relative">
                        <select
                          name="interest"
                          value={form.interest}
                          onChange={handleChange}
                          required
                          className="w-full bg-[#111111] border border-es-stone/25 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 appearance-none cursor-pointer"
                        >
                          <option value="" disabled className="bg-[#111111]">
                            Select an option
                          </option>
                          {interestOptions.map((opt) => (
                            <option key={opt} value={opt} className="bg-[#111111]">
                              {opt}
                            </option>
                          ))}
                        </select>
                        <div className="absolute right-4 top-1/2 -translate-y-1/2 pointer-events-none text-es-stone text-xs">
                          ▾
                        </div>
                      </div>
                    </div>

                    <div className="pt-2">
                      <button
                        onClick={handleSubmit}
                        disabled={loading}
                        className="w-full font-inter text-xs font-medium tracking-[0.2em] uppercase bg-es-gold text-es-black hover:bg-es-gold-dark disabled:opacity-60 py-4 transition-colors duration-300"
                      >
                        {loading ? "Submitting..." : "Submit Enquiry"}
                      </button>
                    </div>

                    <p className="font-inter text-[10px] text-es-stone/60 text-center leading-relaxed">
                      By submitting, you consent to being contacted by Bosana
                      Holdings regarding Europe Square. Your information will
                      not be shared with third parties.
                    </p>
                  </div>
                </>
              ) : (
                // Success state
                <div className="text-center py-8">
                  <div className="w-14 h-14 border border-es-gold mx-auto mb-8 flex items-center justify-center">
                    <svg
                      width="20"
                      height="20"
                      viewBox="0 0 20 20"
                      fill="none"
                      className="text-es-gold"
                    >
                      <path
                        d="M3 10l5 5 9-9"
                        stroke="currentColor"
                        strokeWidth="1.5"
                        strokeLinecap="square"
                      />
                    </svg>
                  </div>
                  <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
                    Enquiry Received
                  </p>
                  <h3 className="font-cormorant text-3xl font-light text-es-cream mb-4">
                    Thank you, {form.firstName}.
                  </h3>
                  <p className="font-inter text-sm font-light text-es-stone mb-10 leading-relaxed">
                    A member of the Europe Square team will be in touch within
                    two business days to discuss your enquiry.
                  </p>
                  <button
                    onClick={handleClose}
                    className="font-inter text-xs font-medium tracking-[0.2em] uppercase border border-es-stone/30 text-es-stone hover:border-es-gold hover:text-es-gold px-8 py-3 transition-colors duration-300"
                  >
                    Close
                  </button>
                </div>
              )}
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
