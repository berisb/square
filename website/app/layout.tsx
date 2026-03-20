import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Europe Square — Sarajevo's New Landmark",
  description:
    "Europe Square is a landmark mixed-use development in Marijin Dvor, Sarajevo. Europe Tower offers 22 floors of premium residences. Europe Center brings 2,650 m² of premier retail to the city's diplomatic heart.",
  keywords:
    "Europe Square, Sarajevo real estate, luxury apartments Sarajevo, Marijin Dvor, Europe Tower, Europe Center, Bosana Holdings",
  openGraph: {
    title: "Europe Square — Sarajevo's New Landmark",
    description:
      "22 floors of premium residences and a landmark retail quarter in Marijin Dvor, Sarajevo.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin="anonymous"
        />
        {/* eslint-disable-next-line @next/next/no-page-custom-font */}
        <link
          href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400;1,500;1,600;1,700&family=Inter:wght@300;400;500;600&display=swap"
          rel="stylesheet"
        />
      </head>
      <body className="bg-[#0d0d0d] text-[#f5f0e8] antialiased">
        {children}
      </body>
    </html>
  );
}
