"use client";

import { useEffect, useRef, useState } from "react";
import { useInView } from "framer-motion";

interface Stat {
  value: string;
  numericValue?: number;
  suffix?: string;
  label: string;
}

const stats: Stat[] = [
  { value: "22", numericValue: 22, suffix: "", label: "Floors" },
  {
    value: "2,650",
    numericValue: 2650,
    suffix: " m²",
    label: "Retail GLA",
  },
  { value: "1", label: "Marijin Dvor Location", suffix: "" },
  { value: "A+", label: "Premium Finishes", suffix: "" },
  { value: "P2", label: "Underground Parking", suffix: "" },
  { value: "2027", numericValue: 2027, suffix: "", label: "Est. Delivery" },
];

function CountUpValue({ stat, active }: { stat: Stat; active: boolean }) {
  const [display, setDisplay] = useState(
    stat.numericValue !== undefined ? "0" : stat.value
  );

  useEffect(() => {
    if (!active || stat.numericValue === undefined) {
      if (stat.numericValue === undefined) setDisplay(stat.value);
      return;
    }

    const target = stat.numericValue;
    const duration = 1800;
    const startTime = performance.now();

    const tick = (now: number) => {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      // Ease out cubic
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = Math.round(eased * target);
      setDisplay(
        current >= 1000
          ? current.toLocaleString("en-US")
          : current.toString()
      );
      if (progress < 1) requestAnimationFrame(tick);
    };

    requestAnimationFrame(tick);
  }, [active, stat]);

  return (
    <span>
      {display}
      {stat.suffix}
    </span>
  );
}

export default function StatStrip() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, margin: "-100px" });

  return (
    <section ref={ref} className="bg-[#111111] py-16 lg:py-20 border-y border-es-gold/10">
      <div className="max-w-screen-xl mx-auto px-6 lg:px-12">
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-y-12 gap-x-6">
          {stats.map((stat) => (
            <div key={stat.label} className="text-center">
              <div className="font-cormorant text-4xl lg:text-5xl font-light text-es-gold mb-3 leading-none">
                <CountUpValue stat={stat} active={isInView} />
              </div>
              <p className="font-inter text-[11px] tracking-[0.18em] uppercase text-es-stone leading-snug">
                {stat.label}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
