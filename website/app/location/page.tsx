"use client";

import { useState } from "react";
import Navbar from "@/components/Navbar";
import LocationSection from "@/components/LocationSection";
import Footer from "@/components/Footer";
import RegisterModal from "@/components/RegisterModal";
import AnimatedSection from "@/components/AnimatedSection";

export default function LocationPage() {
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
              backgroundImage: "url(https://picsum.photos/1920/900?random=12)",
            }}
          />
          <div className="absolute inset-0 bg-gradient-to-t from-es-black via-es-black/50 to-es-black/20" />
          <div className="relative z-10 max-w-screen-xl mx-auto px-6 lg:px-12 pb-16 w-full">
            <AnimatedSection>
              <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-3">
                Sarajevo · Bosnia & Herzegovina
              </p>
              <h1 className="font-cormorant text-5xl lg:text-7xl font-light text-es-cream leading-none uppercase tracking-[0.06em]">
                Marijin Dvor
              </h1>
            </AnimatedSection>
          </div>
        </div>

        <LocationSection />

        {/* Additional context section */}
        <div className="bg-[#0a0a0a] py-24 lg:py-32">
          <div className="max-w-screen-xl mx-auto px-6 lg:px-12">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 lg:gap-24 items-center">
              <AnimatedSection>
                <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-6">
                  The District
                </p>
                <h2 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-8 leading-tight">
                  A District With No Equal
                </h2>
                <div className="w-8 h-[1px] bg-es-gold mb-8" />
                <p className="font-inter text-sm font-light leading-relaxed text-es-stone mb-6">
                  Marijin Dvor has served as the seat of Sarajevo&apos;s political and
                  diplomatic life for over a century. Its wide, tree-lined
                  boulevards &mdash; a legacy of Austro-Hungarian urban planning &mdash;
                  give way to embassies, ministerial buildings, international
                  institutions, and the headquarters of Bosnia&apos;s leading
                  enterprises.
                </p>
                <p className="font-inter text-sm font-light leading-relaxed text-es-stone mb-6">
                  The district occupies a natural amphitheatre in the Miljacka
                  river valley, sheltered by forested hillsides that form a
                  dramatic backdrop visible from every upper floor of Europe
                  Tower. It is, without qualification, Sarajevo&apos;s most
                  distinguished address.
                </p>
                <p className="font-inter text-sm font-light leading-relaxed text-es-stone">
                  The development of Europe Square here is not coincidental &mdash; it
                  is a deliberate choice to build at the centre of the city&apos;s
                  most enduring neighbourhood.
                </p>
              </AnimatedSection>

              <AnimatedSection delay={0.2}>
                <div className="relative overflow-hidden">
                  <img
                    src="https://picsum.photos/800/700?random=15"
                    alt="Marijin Dvor streetscape"
                    className="w-full h-[480px] object-cover"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-es-black/30 to-transparent" />
                  <div className="absolute bottom-6 left-6">
                    <p className="font-inter text-[10px] tracking-[0.18em] uppercase text-es-cream/60">
                      Marijin Dvor, Sarajevo
                    </p>
                  </div>
                </div>
              </AnimatedSection>
            </div>
          </div>
        </div>
      </main>
      <Footer />
      <RegisterModal isOpen={modalOpen} onClose={() => setModalOpen(false)} />
    </>
  );
}
