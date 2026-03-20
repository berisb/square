"use client";

import AnimatedSection from "./AnimatedSection";
import Link from "next/link";

const floorPlans = [
  {
    type: "Studio",
    area: "42–55 m²",
    description:
      "An efficiently designed residence for the discerning urbanite. Floor-to-ceiling glazing, integrated kitchen, and panoramic city outlook.",
  },
  {
    type: "One Bedroom",
    area: "68–85 m²",
    description:
      "Generous proportions, a separate living area, and a private terrace on select floors. Designed for comfort without compromise.",
  },
  {
    type: "Two Bedroom",
    area: "105–135 m²",
    description:
      "Expansive family residences with dual aspects, master suite with en-suite, and uninterrupted views across the Sarajevo valley.",
  },
];

function FloorPlanSVG() {
  return (
    <svg
      viewBox="0 0 200 160"
      className="w-full h-32 opacity-40"
      fill="none"
      stroke="currentColor"
      strokeWidth="1"
    >
      {/* Outer walls */}
      <rect x="20" y="20" width="160" height="120" className="text-es-gold" />
      {/* Internal walls */}
      <line x1="100" y1="20" x2="100" y2="90" className="text-es-stone" />
      <line x1="100" y1="90" x2="180" y2="90" className="text-es-stone" />
      <line x1="20" y1="90" x2="80" y2="90" className="text-es-stone" />
      {/* Door openings */}
      <path d="M 80 90 A 20 20 0 0 1 80 70" className="text-es-stone" />
      {/* Window markers */}
      <line x1="40" y1="20" x2="80" y2="20" strokeWidth="3" className="text-es-gold" />
      <line x1="120" y1="20" x2="165" y2="20" strokeWidth="3" className="text-es-gold" />
      <line x1="20" y1="40" x2="20" y2="80" strokeWidth="3" className="text-es-gold" />
      <line x1="180" y1="40" x2="180" y2="80" strokeWidth="3" className="text-es-gold" />
    </svg>
  );
}

export default function TowerSection() {
  return (
    <section className="bg-es-black">
      {/* Section Header */}
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12 pt-24 lg:pt-36 pb-16">
        <AnimatedSection>
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
            Residential Tower
          </p>
          <h2 className="font-cormorant text-4xl lg:text-6xl font-light text-es-cream leading-tight max-w-2xl">
            Europe Tower
          </h2>
        </AnimatedSection>
      </div>

      {/* Subsection A: Residences Above the City */}
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12 pb-24 lg:pb-32">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 lg:gap-24 items-center">
          <AnimatedSection>
            <div className="relative overflow-hidden">
              <img
                src="https://picsum.photos/800/960?random=5"
                alt="Europe Tower residences"
                className="w-full h-[480px] lg:h-[560px] object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-es-black/40 to-transparent" />
            </div>
          </AnimatedSection>

          <AnimatedSection delay={0.2}>
            <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-6">
              01 — The View
            </p>
            <h3 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-8 leading-tight">
              Residences Above the City
            </h3>
            <div className="w-8 h-[1px] bg-es-gold mb-8" />
            <p className="font-inter text-sm font-light leading-relaxed text-es-stone mb-6">
              Rising 22 floors above Marijin Dvor, Europe Tower offers an
              unparalleled perspective on Sarajevo — from the minaret-studded
              skyline of Baščaršija to the forested hillsides of Trebević
              beyond. Every apartment is positioned to capture this panorama.
            </p>
            <p className="font-inter text-sm font-light leading-relaxed text-es-stone">
              Floor-to-ceiling glazing and recessed terraces on upper floors
              allow residents to live with the city in full view, while
              maintaining the privacy and quietude that befits a residence of
              this standing. The tower&apos;s orientation has been carefully studied
              to maximise natural light throughout the day.
            </p>
          </AnimatedSection>
        </div>
      </div>

      {/* Subsection B: Finishes & Materials */}
      <div className="bg-[#0a0a0a] py-24 lg:py-32">
        <div className="max-w-screen-xl mx-auto px-6 lg:px-12">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 lg:gap-24 items-center">
            <AnimatedSection delay={0.1} className="order-2 lg:order-1">
              <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-6">
                02 — Specification
              </p>
              <h3 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-8 leading-tight">
                Finishes & Materials
              </h3>
              <div className="w-8 h-[1px] bg-es-gold mb-8" />
              <p className="font-inter text-sm font-light leading-relaxed text-es-stone mb-6">
                Every surface, fitting, and fixture within Europe Tower has been
                selected through a rigorous specification process overseen by
                the project&apos;s design team. The palette draws on Sarajevo&apos;s
                dual architectural heritage &mdash; the warmth of Ottoman stone
                alongside the precision of Austro-Hungarian craftsmanship.
              </p>
              <div className="grid grid-cols-1 gap-4 mt-8">
                {[
                  ["Flooring", "Italian large-format porcelain, engineered oak in bedrooms"],
                  ["Kitchen", "Bespoke joinery, Silestone worktops, Gaggenau appliances"],
                  ["Bathrooms", "Full-height marble wall cladding, Hansgrohe fittings"],
                  ["Windows", "Triple-glazed, thermally broken aluminium frames"],
                  ["Ceilings", "3m floor-to-ceiling throughout, recessed lighting system"],
                ].map(([item, detail]) => (
                  <div key={item} className="flex gap-6 border-b border-es-stone/10 pb-4">
                    <span className="font-inter text-xs font-medium tracking-[0.1em] uppercase text-es-gold min-w-[100px]">
                      {item}
                    </span>
                    <span className="font-inter text-xs font-light text-es-stone leading-relaxed">
                      {detail}
                    </span>
                  </div>
                ))}
              </div>
            </AnimatedSection>

            <AnimatedSection className="order-1 lg:order-2">
              <div className="relative overflow-hidden">
                <img
                  src="https://picsum.photos/800/960?random=6"
                  alt="Europe Tower finishes"
                  className="w-full h-[480px] lg:h-[560px] object-cover"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-es-black/40 to-transparent" />
              </div>
            </AnimatedSection>
          </div>
        </div>
      </div>

      {/* Subsection C: Floor Plans */}
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12 py-24 lg:py-32">
        <AnimatedSection className="mb-16">
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
            03 — Residences
          </p>
          <h3 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream leading-tight">
            Apartment Configurations
          </h3>
        </AnimatedSection>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {floorPlans.map((plan, i) => (
            <AnimatedSection key={plan.type} delay={i * 0.15}>
              <div className="border border-es-stone/20 p-8 hover:border-es-gold/40 transition-colors duration-500">
                <div className="text-es-stone mb-6">
                  <FloorPlanSVG />
                </div>
                <div className="w-full h-[1px] bg-es-gold/20 mb-8" />
                <p className="font-cormorant text-2xl font-light text-es-cream mb-2">
                  {plan.type}
                </p>
                <p className="font-inter text-xs tracking-[0.15em] text-es-gold mb-4 uppercase">
                  {plan.area}
                </p>
                <p className="font-inter text-xs font-light leading-relaxed text-es-stone mb-8">
                  {plan.description}
                </p>
                <div className="flex items-center justify-between">
                  <span className="font-inter text-[10px] tracking-[0.2em] uppercase text-es-stone">
                    Price
                  </span>
                  <span className="font-cormorant text-lg font-light text-es-cream italic">
                    On Request
                  </span>
                </div>
              </div>
            </AnimatedSection>
          ))}
        </div>
      </div>

      {/* Tower CTA */}
      <div className="border-t border-es-gold/10 py-16 lg:py-20">
        <div className="max-w-screen-xl mx-auto px-6 lg:px-12 text-center">
          <AnimatedSection>
            <p className="font-cormorant text-2xl lg:text-3xl font-light italic text-es-cream mb-8">
              Residences at Europe Tower are available by private appointment.
            </p>
            <Link
              href="/contact"
              className="inline-block font-inter text-xs font-medium tracking-[0.2em] uppercase bg-es-gold text-es-black hover:bg-es-gold-dark px-12 py-4 transition-colors duration-300"
            >
              Register Interest in Europe Tower
            </Link>
          </AnimatedSection>
        </div>
      </div>
    </section>
  );
}
