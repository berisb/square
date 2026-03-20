"use client";

import { motion } from "framer-motion";
import Link from "next/link";

const words = ["Where", "Sarajevo\u2019s", "Future", "Takes", "Shape"];

export default function HeroSection(_props: { onRegisterClick?: () => void }) {
  return (
    <section className="relative w-full h-screen min-h-[600px] flex items-center justify-center overflow-hidden">
      {/* Video background */}
      <video
        autoPlay
        muted
        loop
        playsInline
        className="absolute inset-0 w-full h-full object-cover"
        poster="https://picsum.photos/1920/1080?random=1"
      >
        <source src="/videos/hero.mp4" type="video/mp4" />
      </video>

      {/* Fallback image */}
      <div
        className="absolute inset-0 bg-cover bg-center"
        style={{
          backgroundImage: "url(https://picsum.photos/1920/1080?random=1)",
        }}
      />

      {/* Dark overlay */}
      <div className="absolute inset-0 bg-gradient-to-b from-black/70 via-black/55 to-black/75" />

      {/* Content */}
      <div className="relative z-10 text-center px-6 max-w-4xl mx-auto">
        {/* Eyebrow */}
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="font-inter text-xs font-medium tracking-[0.35em] uppercase text-es-gold mb-8"
        >
          Marijin Dvor · Sarajevo
        </motion.p>

        {/* Headline — word by word */}
        <h1 className="font-cormorant text-5xl sm:text-6xl lg:text-7xl xl:text-8xl font-light text-es-cream leading-[1.05] mb-8">
          {words.map((word, i) => (
            <motion.span
              key={word}
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{
                duration: 0.6,
                delay: 0.4 + i * 0.12,
                ease: [0.25, 0.1, 0.25, 1],
              }}
              className="inline-block mr-[0.25em]"
            >
              {word}
            </motion.span>
          ))}
        </h1>

        {/* Subline */}
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7, delay: 1.1 }}
          className="font-inter text-base sm:text-lg font-light text-es-cream/70 tracking-wide mb-12"
        >
          22 floors of premium residences. A new landmark for the city.
        </motion.p>

        {/* CTAs */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7, delay: 1.4 }}
          className="flex flex-col sm:flex-row gap-4 justify-center items-center"
        >
          <Link
            href="/europe-tower"
            className="font-inter text-xs font-medium tracking-[0.18em] uppercase bg-es-gold text-es-black hover:bg-es-gold-dark px-10 py-4 transition-colors duration-300 w-full sm:w-auto text-center"
          >
            Explore Residences
          </Link>
          <Link
            href="/europe-center"
            className="font-inter text-xs font-medium tracking-[0.18em] uppercase border border-es-cream/50 text-es-cream hover:border-es-gold hover:text-es-gold px-10 py-4 transition-colors duration-300 w-full sm:w-auto text-center"
          >
            The Retail Quarter
          </Link>
        </motion.div>
      </div>

      {/* Scroll indicator */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 2, duration: 0.8 }}
        className="absolute bottom-10 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2"
      >
        <span className="font-inter text-[10px] tracking-[0.25em] uppercase text-es-stone">
          Scroll
        </span>
        <motion.div
          animate={{ y: [0, 8, 0] }}
          transition={{ repeat: Infinity, duration: 1.8, ease: "easeInOut" }}
          className="w-[1px] h-8 bg-gradient-to-b from-es-gold to-transparent"
        />
      </motion.div>
    </section>
  );
}
