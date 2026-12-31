
import { useState } from "react";
import type { ReactNode } from "react";

import {
  FileText,
  Menu,
  X,
  ArrowUpRight
} from "lucide-react";

interface LayoutProps {
  children: ReactNode;
  page: "home" | "app";
  onNavigate: (page: "home" | "app") => void;
}

export default function Layout({
  children,
  page,
  onNavigate
}: LayoutProps) {

  const [menuOpen, setMenuOpen] = useState(false);

  function goTo(section: string) {

    if (page !== "home") {
      onNavigate("home");

      setMenuOpen(false);

      setTimeout(() => {
        document
          .getElementById(section)
          ?.scrollIntoView({
            behavior: "smooth"
          });
      }, 100);

    } else {

      document
        .getElementById(section)
        ?.scrollIntoView({
          behavior: "smooth"
        });

      setMenuOpen(false);
    }
  }

  /*
   * ANALYSIS WORKSPACE
   * No public website header or footer.
   */

  if (page === "app") {
    return <>{children}</>;
  }

  /*
   * PUBLIC HOME WEBSITE
   */

  return (

    <>

      <header className="site-header">

        <div className="site-header-inner">

          {/* BRAND */}

          <button
            className="site-brand"
            onClick={() => onNavigate("home")}
            aria-label="BriefReady home"
          >

            <span className="site-brand-icon">
              <FileText size={22} />
            </span>

            <span>BriefReady</span>

            <span className="brand-ai">
              AI
            </span>

          </button>

          {/* NAVIGATION */}

          <nav
            className={`site-nav ${
              menuOpen ? "nav-open" : ""
            }`}
          >

            <button
              onClick={() => onNavigate("home")}
            >
              Home
            </button>

            <button
              onClick={() => goTo("features")}
            >
              Features
            </button>

            <button
              onClick={() => goTo("how-it-works")}
            >
              How it works
            </button>

            <button
              onClick={() => goTo("about")}
            >
              About
            </button>

            <button
              onClick={() => goTo("contact")}
            >
              Contact
            </button>

            <button
              className="mobile-launch"
              onClick={() => {
                onNavigate("app");
                setMenuOpen(false);
              }}
            >
              Launch workspace
              <ArrowUpRight size={16} />
            </button>

          </nav>

          {/* DESKTOP CTA */}

          <button
            className="header-cta"
            onClick={() => onNavigate("app")}
          >
            Launch workspace
            <ArrowUpRight size={16} />
          </button>

          {/* MOBILE MENU */}

          <button
            className="mobile-menu-button"
            onClick={() => setMenuOpen(!menuOpen)}
            aria-label="Toggle navigation"
          >

            {menuOpen ? (
              <X size={23} />
            ) : (
              <Menu size={23} />
            )}

          </button>

        </div>

      </header>

      {/* HOME PAGE */}

      <main className="public-main">
        {children}
      </main>

      {/* HOME PAGE FOOTER */}

      <footer className="site-footer">

        <div className="footer-inner">

          <button
            className="footer-brand"
            onClick={() => onNavigate("home")}
          >
            <FileText size={19} />
            BriefReady
          </button>

          <p>
            Clear requirements. Better project decisions.
          </p>

          <span>
            © {new Date().getFullYear()} BriefReady
          </span>

        </div>

      </footer>

    </>

  );
}
