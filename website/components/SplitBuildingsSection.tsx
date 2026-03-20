"use client";

import { motion } from "framer-motion";
import Link from "next/link";

export default function SplitBuildingsSection() {
  return (
    <section className="w-full h-screen flex flex-col lg:flex-row">
      {/* LEFT — Europe Tower */}
      <motion.div
        className="relative flex-1 flex items-end overflow-hidden group cursor-pointer"
        whileHover="hover"
      >
        <Link href="/europe-tower" className="absolute inset-0 z-10" aria-label="Europe Tower" />

        {/* Background image */}
        <div
          className="absolute inset-0 bg-cover bg-center transition-transform duration-700 ease-out group-hover:scale-[1.02]"
          style={{
            backgroundImage: "url(https://picsum.photos/960/1080?random=3)",
          }}
        />

        {/* Gradient overlay */}
        <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-black/30 to-black/10" />

        {/* Gold tint on hover */}
        <motion.div
          initial={{ opacity: 0 }}
          variants={{ hover: { opacity: 1 } }}
          transition={{ duration: 0.4 }}
          className="absolute inset-0 bg-es-gold/10"
        />

        {/* Content */}
        <div className="relative z-10 p-10 lg:p-16 pb-14 lg:pb-20 w-full">
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
            Residential
          </p>
          <h2 className="font-cormorant text-4xl lg:text-5xl xl:text-6xl font-light tracking-[0.08em] uppercase text-es-cream mb-4 leading-none">
            Europe Tower
          </h2>
          <div className="w-10 h-[1px] bg-es-gold mb-6" />
          <p className="font-inter text-sm font-light text-es-cream/70 mb-8 tracking-wide">
            22 Floors · Premium Residences · For Sale
          </p>
          <motion.div
            variants={{ hover: { x: 6 } }}
            transition={{ duration: 0.3 }}
            className="font-inter text-xs font-medium tracking-[0.18em] uppercase text-es-gold inline-flex items-center gap-3"
          >
            View Apartments
            <span className="text-base">→</span>
          </motion.div>
        </div>
      </motion.div>

      {/* Divider */}
      <div className="hidden lg:block w-[1px] bg-es-gold/20 flex-shrink-0" />

      {/* RIGHT — Europe Center */}
      <motion.div
        className="relative flex-1 flex items-end overflow-hidden group cursor-pointer"
        whileHover="hover"
      >
        <Link href="/europe-center" className="absolute inset-0 z-10" aria-label="Europe Center" />

        {/* Background image */}
        <div
          className="absolute inset-0 bg-cover bg-center transition-transform duration-700 ease-out group-hover:scale-[1.02]"
          style={{
            backgroundImage: "url(https://picsum.photos/960/1080?random=4)",
          }}
        />

        {/* Gradient overlay */}
        <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-black/30 to-black/10" />

        {/* Gold tint on hover */}
        <motion.div
          initial={{ opacity: 0 }}
          variants={{ hover: { opacity: 1 } }}
          transition={{ duration: 0.4 }}
          className="absolute inset-0 bg-es-gold/10"
        />

        {/* Content */}
        <div className="relative z-10 p-10 lg:p-16 pb-14 lg:pb-20 w-full">
          <p className="font-inter text-[10px] tracking-[0.3em] uppercase text-es-gold mb-4">
            Retail & Commercial
          </p>
          <h2 className="font-cormorant text-4xl lg:text-5xl xl:text-6xl font-light tracking-[0.08em] uppercase text-es-cream mb-4 leading-none">
            Europe Center
          </h2>
          <div className="w-10 h-[1px] bg-es-gold mb-6" />
          <p className="font-inter text-sm font-light text-es-cream/70 mb-8 tracking-wide">
            2,650 m² · Retail & Commercial · Ground Floor
          </p>
          <motion.div
            variants={{ hover: { x: 6 } }}
            transition={{ duration: 0.3 }}
            className="font-inter text-xs font-medium tracking-[0.18em] uppercase text-es-gold inline-flex items-center gap-3"
          >
            Explore the Quarter
            <span className="text-base">→</span>
          </motion.div>
        </div>
      </motion.div>
    </section>
  );
}
