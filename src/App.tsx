import { useEffect, useState } from "react";
import { PHONE_HREF, WHATSAPP_HREF } from "./data";
import { CookieNotice, Footer, Nav } from "./components/Layout";
import { Phone, WhatsApp, useRoute } from "./components/ui";
import Home from "./pages/Home";
import Case from "./pages/Case";
import Legal from "./pages/Legal";

function FloatingContact() {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const updateVisibility = () => {
      const hero = document.getElementById("home-hero");
      setVisible(hero ? hero.getBoundingClientRect().bottom <= 0 : window.scrollY > 300);
    };

    updateVisibility();
    window.addEventListener("scroll", updateVisibility, { passive: true });
    return () => window.removeEventListener("scroll", updateVisibility);
  }, []);

  if (!visible) return null;

  return (
    <div className="animate-fade-up fixed bottom-24 right-5 z-40 flex flex-col gap-3 sm:bottom-6 sm:right-6">
      <a
        href={PHONE_HREF}
        aria-label="Call us"
        title="Call us"
        className="flex h-12 w-12 items-center justify-center rounded-full bg-forest text-paper shadow-lg shadow-forest/25 transition hover:scale-105 hover:bg-moss"
      >
        <Phone className="h-5 w-5" />
      </a>
      <a
        href={WHATSAPP_HREF}
        target="_blank"
        rel="noreferrer"
        aria-label="Chat with us on WhatsApp"
        title="WhatsApp"
        className="flex h-12 w-12 items-center justify-center rounded-full bg-[#25d366] text-[#10251a] shadow-lg shadow-forest/20 transition hover:scale-105 hover:bg-[#20bd5a]"
      >
        <WhatsApp className="h-5 w-5" />
      </a>
    </div>
  );
}

export default function App() {
  const route = useRoute();

  // reset scroll on page change (goHome then scrolls to a section if requested)
  useEffect(() => {
    window.scrollTo({ top: 0, left: 0, behavior: "instant" as ScrollBehavior });
  }, [route]);

  let page;
  if (route.startsWith("work/")) page = <Case key={route} slug={route.slice(5)} />;
  else if (route === "privacy") page = <Legal kind="privacy" />;
  else if (route === "terms") page = <Legal kind="terms" />;
  else page = <Home />;

  return (
    <div className="min-h-screen overflow-x-hidden bg-paper">
      <Nav />
      <FloatingContact />
      <main>{page}</main>
      <Footer />
      <CookieNotice />
    </div>
  );
}
