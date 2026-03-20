"use client";

import AnimatedSection from "./AnimatedSection";

const locationHighlights = [
  {
    time: "5 min",
    label: "Baščaršija Old Town",
    description:
      "The historic Ottoman bazaar quarter — the cultural heart of Sarajevo — is a short walk or drive from Europe Square.",
  },
  {
    time: "Walking",
    label: "BBI Center",
    description:
      "Bosnia's premier shopping and commercial complex is immediately adjacent, drawing consistent footfall to the district.",
  },
  {
    time: "Adjacent",
    label: "National Museum",
    description:
      "The National Museum of Bosnia and Herzegovina sits directly alongside the development site, lending the quarter cultural authority.",
  },
  {
    time: "Direct",
    label: "Airport Road",
    description:
      "Sarajevo International Airport is accessible via the main arterial route through Marijin Dvor, offering convenient connectivity.",
  },
];

export default function LocationSection() {
  return (
    <section className="bg-es-black py-24 lg:py-36">
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12">
        {/* Header */}
        <AnimatedSection className="mb-16">
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
            Location
          </p>
          <h2 className="font-cormorant text-4xl lg:text-6xl font-light text-es-cream leading-tight max-w-2xl mb-8">
            The Heart of Sarajevo
          </h2>
          <div className="w-8 h-[1px] bg-es-gold mb-8" />
          <p className="font-inter text-sm font-light leading-relaxed text-es-stone max-w-2xl">
            Marijin Dvor is Sarajevo&apos;s diplomatic and business district &mdash; home to
            embassies, ministries, BBI Center, and the National Museum. It is
            the city&apos;s most distinguished address, where institutional prestige
            and commercial activity coexist at the highest level. Europe Square
            occupies a landmark site at its centre &mdash; a position that commands
            attention and will not be repeated.
          </p>
        </AnimatedSection>

        {/* Map */}
        <AnimatedSection delay={0.15} className="mb-16 lg:mb-24">
          <div className="relative w-full h-[400px] lg:h-[500px] overflow-hidden border border-es-gold/10">
            <iframe
              src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2878.8!2d18.3990!3d43.8563!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4775d0e79f1e7b5d%3A0x49e79db91b3a3f0c!2sMarijin%20Dvor%2C%20Sarajevo!5e0!3m2!1sen!2sba!4v1699000000000!5m2!1sen!2sba"
              width="100%"
              height="100%"
              style={{ border: 0, filter: "invert(90%) hue-rotate(180deg) saturate(0.5)" }}
              allowFullScreen
              loading="lazy"
              referrerPolicy="no-referrer-when-downgrade"
              title="Europe Square Location — Marijin Dvor, Sarajevo"
            />
            {/* Overlay pin */}
            <div className="absolute inset-0 pointer-events-none flex items-center justify-center">
              <div className="bg-es-gold text-es-black px-4 py-2 font-inter text-[10px] tracking-[0.2em] uppercase font-medium shadow-lg">
                Europe Square
              </div>
            </div>
          </div>
        </AnimatedSection>

        {/* Location Highlights */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8 lg:gap-6">
          {locationHighlights.map((item, i) => (
            <AnimatedSection key={item.label} delay={i * 0.1}>
              <div className="border-t border-es-gold/25 pt-8">
                <p className="font-cormorant text-3xl lg:text-4xl font-light text-es-gold mb-2 leading-none">
                  {item.time}
                </p>
                <p className="font-inter text-xs font-medium tracking-[0.15em] uppercase text-es-cream mb-4">
                  {item.label}
                </p>
                <p className="font-inter text-xs font-light leading-relaxed text-es-stone">
                  {item.description}
                </p>
              </div>
            </AnimatedSection>
          ))}
        </div>
      </div>
    </section>
  );
}
