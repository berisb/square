"use client";

import AnimatedSection from "./AnimatedSection";

export default function IntroSection() {
  return (
    <section id="overview" className="bg-es-black py-24 lg:py-36">
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12">
        <div className="grid grid-cols-1 lg:grid-cols-5 gap-16 lg:gap-20 items-start">
          {/* Left — blockquote (60%) */}
          <AnimatedSection className="lg:col-span-3">
            <blockquote>
              <p className="font-cormorant text-3xl sm:text-4xl lg:text-5xl font-light italic text-es-cream leading-[1.25] tracking-tight">
                &ldquo;A development of this scale has not been seen in Sarajevo
                before. Europe Square is not just real estate &mdash; it is a new
                chapter for the city.&rdquo;
              </p>
              <footer className="mt-8">
                <span className="font-inter text-xs tracking-[0.2em] uppercase text-es-stone">
                  — Bosana Holdings
                </span>
              </footer>
            </blockquote>
          </AnimatedSection>

          {/* Right — image + context (40%) */}
          <AnimatedSection className="lg:col-span-2" delay={0.2}>
            <div className="space-y-8">
              <div className="relative overflow-hidden">
                <img
                  src="https://picsum.photos/800/600?random=2"
                  alt="Marijin Dvor, Sarajevo"
                  className="w-full h-64 lg:h-72 object-cover grayscale hover:grayscale-0 transition-all duration-700"
                />
                <div className="absolute inset-0 bg-es-black/20" />
              </div>

              <div className="border-l-2 border-es-gold pl-6">
                <h3 className="font-cormorant text-lg font-medium tracking-[0.12em] uppercase text-es-gold mb-4">
                  Marijin Dvor
                </h3>
                <p className="font-inter text-sm font-light leading-relaxed text-es-stone">
                  Sarajevo&apos;s diplomatic and business quarter, Marijin Dvor is
                  home to foreign embassies, government ministries, and the
                  city&apos;s most prestigious commercial addresses. It is here that
                  the BBI Center &mdash; Bosnia&apos;s largest shopping complex &mdash;
                  anchors the district&apos;s modern identity, alongside the National
                  Museum of Bosnia and Herzegovina and the American Embassy.
                </p>
                <p className="font-inter text-sm font-light leading-relaxed text-es-stone mt-4">
                  Europe Square occupies one of the last great development sites
                  at the heart of this quarter — a position that cannot be
                  replicated.
                </p>
              </div>
            </div>
          </AnimatedSection>
        </div>
      </div>
    </section>
  );
}
