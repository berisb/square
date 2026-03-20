"use client";

import { useState } from "react";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import RegisterModal from "@/components/RegisterModal";
import AnimatedSection from "@/components/AnimatedSection";

interface ContactForm {
  firstName: string;
  lastName: string;
  email: string;
  phone: string;
  subject: string;
  message: string;
}

export default function ContactPage() {
  const [modalOpen, setModalOpen] = useState(false);
  const [form, setForm] = useState<ContactForm>({
    firstName: "",
    lastName: "",
    email: "",
    phone: "",
    subject: "",
    message: "",
  });
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>
  ) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setTimeout(() => {
      setLoading(false);
      setSubmitted(true);
    }, 1200);
  };

  return (
    <>
      <Navbar onRegisterClick={() => setModalOpen(true)} />
      <main className="bg-es-black">
        {/* Hero */}
        <div className="pt-32 lg:pt-40 pb-20 lg:pb-28">
          <div className="max-w-screen-xl mx-auto px-6 lg:px-12">
            <AnimatedSection>
              <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
                Get in Touch
              </p>
              <h1 className="font-cormorant text-5xl lg:text-7xl font-light text-es-cream leading-tight max-w-2xl">
                Contact Europe Square
              </h1>
            </AnimatedSection>
          </div>
        </div>

        <div className="max-w-screen-xl mx-auto px-6 lg:px-12 pb-24 lg:pb-36">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-16 lg:gap-20">
            {/* Contact info */}
            <AnimatedSection className="lg:col-span-4" delay={0.1}>
              <div className="space-y-12">
                <div>
                  <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-4">
                    Developer
                  </p>
                  <p className="font-cormorant text-xl font-light text-es-cream mb-2">
                    Bosana Holdings
                  </p>
                  <p className="font-inter text-xs font-light text-es-stone leading-relaxed">
                    Sarajevo, Bosnia & Herzegovina
                  </p>
                </div>

                <div>
                  <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-4">
                    Sales Enquiries
                  </p>
                  <p className="font-inter text-xs font-light text-es-stone leading-relaxed">
                    For residential apartment enquiries at Europe Tower, including
                    pricing, availability, and viewing arrangements.
                  </p>
                </div>

                <div>
                  <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-4">
                    Leasing Enquiries
                  </p>
                  <p className="font-inter text-xs font-light text-es-stone leading-relaxed">
                    For retail and commercial leasing at Europe Center, including
                    unit sizes, terms, and brand-fit discussions.
                  </p>
                </div>

                <div>
                  <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-4">
                    Investment
                  </p>
                  <p className="font-inter text-xs font-light text-es-stone leading-relaxed">
                    For investment enquiries and bulk purchase discussions,
                    direct communication with the Bosana Holdings principal team
                    is available upon request.
                  </p>
                </div>

                {/* Separator */}
                <div className="border-t border-es-gold/15 pt-12">
                  <p className="font-inter text-[10px] tracking-[0.22em] uppercase text-es-stone mb-4">
                    Location
                  </p>
                  <p className="font-cormorant text-xl font-light text-es-cream mb-2">
                    Marijin Dvor
                  </p>
                  <p className="font-inter text-xs font-light text-es-stone leading-relaxed">
                    Sarajevo, Federation of Bosnia<br />and Herzegovina
                  </p>
                </div>
              </div>
            </AnimatedSection>

            {/* Contact Form */}
            <AnimatedSection className="lg:col-span-8" delay={0.2}>
              {!submitted ? (
                <div>
                  <h2 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-10 leading-tight">
                    Send an Enquiry
                  </h2>

                  <form onSubmit={handleSubmit} className="space-y-6">
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                      <div>
                        <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                          First Name *
                        </label>
                        <input
                          name="firstName"
                          value={form.firstName}
                          onChange={handleChange}
                          required
                          className="w-full bg-transparent border border-es-stone/20 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/30"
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
                          className="w-full bg-transparent border border-es-stone/20 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/30"
                          placeholder="Last name"
                        />
                      </div>
                    </div>

                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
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
                          className="w-full bg-transparent border border-es-stone/20 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/30"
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
                          className="w-full bg-transparent border border-es-stone/20 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 placeholder:text-es-stone/30"
                          placeholder="+387 ..."
                        />
                      </div>
                    </div>

                    <div>
                      <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                        Subject *
                      </label>
                      <div className="relative">
                        <select
                          name="subject"
                          value={form.subject}
                          onChange={handleChange}
                          required
                          className="w-full bg-es-black border border-es-stone/20 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 appearance-none cursor-pointer"
                        >
                          <option value="" disabled className="bg-es-black">
                            Select enquiry type
                          </option>
                          <option value="Residential Apartment" className="bg-es-black">Residential Apartment</option>
                          <option value="Retail Space" className="bg-es-black">Retail Space</option>
                          <option value="Investment Enquiry" className="bg-es-black">Investment Enquiry</option>
                          <option value="General" className="bg-es-black">General</option>
                        </select>
                        <div className="absolute right-4 top-1/2 -translate-y-1/2 pointer-events-none text-es-stone text-xs">
                          ▾
                        </div>
                      </div>
                    </div>

                    <div>
                      <label className="block font-inter text-[10px] tracking-[0.18em] uppercase text-es-stone mb-2">
                        Message *
                      </label>
                      <textarea
                        name="message"
                        value={form.message}
                        onChange={handleChange}
                        required
                        rows={6}
                        className="w-full bg-transparent border border-es-stone/20 text-es-cream font-inter text-sm px-4 py-3 focus:outline-none focus:border-es-gold transition-colors duration-200 resize-none placeholder:text-es-stone/30"
                        placeholder="Please describe your interest or enquiry in detail..."
                      />
                    </div>

                    <div>
                      <button
                        type="submit"
                        disabled={loading}
                        className="font-inter text-xs font-medium tracking-[0.2em] uppercase bg-es-gold text-es-black hover:bg-es-gold-dark disabled:opacity-60 px-12 py-4 transition-colors duration-300"
                      >
                        {loading ? "Sending..." : "Submit Enquiry"}
                      </button>
                    </div>

                    <p className="font-inter text-[10px] text-es-stone/50 leading-relaxed max-w-lg">
                      By submitting this form, you consent to Bosana Holdings
                      contacting you regarding your enquiry. We do not share
                      personal data with third parties.
                    </p>
                  </form>
                </div>
              ) : (
                <div className="border border-es-gold/20 p-12 lg:p-16 text-center max-w-lg mx-auto">
                  <div className="w-14 h-14 border border-es-gold mx-auto mb-8 flex items-center justify-center">
                    <svg width="20" height="20" viewBox="0 0 20 20" fill="none" className="text-es-gold">
                      <path d="M3 10l5 5 9-9" stroke="currentColor" strokeWidth="1.5" strokeLinecap="square" />
                    </svg>
                  </div>
                  <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
                    Enquiry Received
                  </p>
                  <h3 className="font-cormorant text-3xl font-light text-es-cream mb-4">
                    Thank you, {form.firstName}.
                  </h3>
                  <p className="font-inter text-sm font-light text-es-stone leading-relaxed">
                    A member of the Europe Square team will review your message
                    and respond within two business days.
                  </p>
                </div>
              )}
            </AnimatedSection>
          </div>
        </div>
      </main>
      <Footer />
      <RegisterModal isOpen={modalOpen} onClose={() => setModalOpen(false)} />
    </>
  );
}
