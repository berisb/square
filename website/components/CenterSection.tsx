"use client";

import AnimatedSection from "./AnimatedSection";
import Link from "next/link";

const retailSpecs = [
  { label: "Total GLA", value: "2,650 m²" },
  { label: "Levels", value: "Ground + Podium" },
  { label: "Location", value: "Marijin Dvor, Sarajevo" },
  { label: "Parking", value: "Underground Access" },
  { label: "Footfall", value: "High — Diplomatic Quarter" },
  { label: "Status", value: "Leasing Enquiries Open" },
];

export default function CenterSection() {
  return (
    <section className="bg-[#0a0a0a]">
      {/* Section Header */}
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12 pt-24 lg:pt-36 pb-16">
        <AnimatedSection>
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
            Retail & Commercial
          </p>
          <h2 className="font-cormorant text-4xl lg:text-6xl font-light text-es-cream leading-tight max-w-2xl">
            Europe Center
          </h2>
        </AnimatedSection>
      </div>

      {/* The Retail Quarter — full-width image backdrop */}
      <div className="relative h-[500px] lg:h-[600px] overflow-hidden mb-24 lg:mb-32">
        <img
          src="https://picsum.photos/1920/700?random=7"
          alt="Europe Center retail quarter"
          className="w-full h-full object-cover"
        />
        <div className="absolute inset-0 bg-gradient-to-r from-es-black/90 via-es-black/60 to-es-black/20" />
        <div className="absolute inset-0 flex items-center">
          <div className="max-w-screen-xl mx-auto px-6 lg:px-12 w-full">
            <AnimatedSection className="max-w-xl">
              <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-6">
                01 — The Quarter
              </p>
              <h3 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-6 leading-tight">
                The Retail Quarter
              </h3>
              <div className="w-8 h-[1px] bg-es-gold mb-8" />
              <p className="font-inter text-sm font-light leading-relaxed text-es-cream/70 mb-4">
                Europe Center occupies the ground and podium floors of the
                Europe Square development, offering 2,650 square metres of
                contiguous retail and commercial space in the heart of Marijin
                Dvor. It is the most prominent commercial frontage to come to
                market in Sarajevo in over a decade.
              </p>
              <p className="font-inter text-sm font-light leading-relaxed text-es-cream/70">
                The space is suited to international and regional retail brands,
                food and beverage operators, professional services, and
                flagship concepts seeking a prestigious Sarajevo address. Direct
                access from the street and connection to the building&apos;s
                underground parking gives Europe Center an operational advantage
                unmatched in the district.
              </p>
            </AnimatedSection>
          </div>
        </div>
      </div>

      {/* Tenant Opportunity Callout */}
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12 pb-24 lg:pb-32">
        <AnimatedSection>
          <div className="border border-es-gold/60 p-10 lg:p-14 max-w-3xl mx-auto text-center">
            <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-6">
              Tenant Opportunity
            </p>
            <p className="font-cormorant text-2xl lg:text-3xl font-light italic text-es-cream mb-6 leading-relaxed">
              &ldquo;Interested in becoming a tenant? We are currently in discussion
              with international and regional brands.&rdquo;
            </p>
            <div className="w-12 h-[1px] bg-es-gold mx-auto mb-8" />
            <p className="font-inter text-sm font-light text-es-stone mb-10 max-w-lg mx-auto">
              Europe Center represents a rare opportunity to secure a flagship
              position in Sarajevo&apos;s most prestigious new mixed-use development.
              Leasing discussions are now open on a pre-commitment basis.
            </p>
            <Link
              href="/contact"
              className="inline-block font-inter text-xs font-medium tracking-[0.2em] uppercase border border-es-gold text-es-gold hover:bg-es-gold hover:text-es-black px-10 py-4 transition-all duration-300"
            >
              Enquire About Retail Space →
            </Link>
          </div>
        </AnimatedSection>

        {/* Retail Specifications */}
        <AnimatedSection delay={0.2} className="mt-24 lg:mt-32">
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-6">
            02 — Specifications
          </p>
          <h3 className="font-cormorant text-3xl lg:text-4xl font-light text-es-cream mb-12 leading-tight">
            Retail Specifications
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
            {retailSpecs.map((spec) => (
              <div
                key={spec.label}
                className="border-t border-es-gold/20 pt-6"
              >
                <p className="font-inter text-[10px] tracking-[0.2em] uppercase text-es-stone mb-2">
                  {spec.label}
                </p>
                <p className="font-cormorant text-2xl font-light text-es-cream">
                  {spec.value}
                </p>
              </div>
            ))}
          </div>
        </AnimatedSection>
      </div>
    </section>
  );
}
