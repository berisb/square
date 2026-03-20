"use client";

import { useState } from "react";
import Navbar from "@/components/Navbar";
import CenterSection from "@/components/CenterSection";
import Footer from "@/components/Footer";
import RegisterModal from "@/components/RegisterModal";
import AnimatedSection from "@/components/AnimatedSection";

export default function EuropeCenterPage() {
  const [modalOpen, setModalOpen] = useState(false);

  return (
    <>
      <Navbar onRegisterClick={() => setModalOpen(true)} />
      <main>
        {/* Page Hero */}
        <div className="relative h-[55vh] min-h-[420px] flex items-end overflow-hidden">
          <div
            className="absolute inset-0 bg-cover bg-center"
            style={{
              backgroundImage: "url(https://picsum.photos/1920/900?random=11)",
            }}
          />
          <div className="absolute inset-0 bg-gradient-to-t from-es-black via-es-black/50 to-es-black/20" />
          <div className="relative z-10 max-w-screen-xl mx-auto px-6 lg:px-12 pb-16 w-full">
            <AnimatedSection>
              <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-3">
                Retail & Commercial · Marijin Dvor
              </p>
              <h1 className="font-cormorant text-5xl lg:text-7xl font-light text-es-cream leading-none uppercase tracking-[0.06em]">
                Europe Center
              </h1>
            </AnimatedSection>
          </div>
        </div>

        <CenterSection />
      </main>
      <Footer />
      <RegisterModal isOpen={modalOpen} onClose={() => setModalOpen(false)} />
    </>
  );
}
