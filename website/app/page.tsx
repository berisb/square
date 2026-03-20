"use client";

import { useState } from "react";
import Navbar from "@/components/Navbar";
import HeroSection from "@/components/HeroSection";
import IntroSection from "@/components/IntroSection";
import SplitBuildingsSection from "@/components/SplitBuildingsSection";
import StatStrip from "@/components/StatStrip";
import TowerSection from "@/components/TowerSection";
import CenterSection from "@/components/CenterSection";
import LocationSection from "@/components/LocationSection";
import RegisterModal from "@/components/RegisterModal";
import Footer from "@/components/Footer";

export default function HomePage() {
  const [modalOpen, setModalOpen] = useState(false);

  return (
    <>
      <Navbar onRegisterClick={() => setModalOpen(true)} />
      <main>
        <HeroSection onRegisterClick={() => setModalOpen(true)} />
        <IntroSection />
        <SplitBuildingsSection />
        <StatStrip />
        <TowerSection />
        <CenterSection />
        <LocationSection />
      </main>
      <Footer />
      <RegisterModal isOpen={modalOpen} onClose={() => setModalOpen(false)} />
    </>
  );
}
