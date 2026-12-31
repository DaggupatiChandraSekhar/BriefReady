
import { useState } from "react";
import type { ReactNode } from "react";

import {
  LayoutDashboard,
  FileSearch,
  History,
  Settings,
  FileText,
  ChevronDown,
  UserRound,
  LogOut,
  Plus,
  ArrowRight,
  Menu,
  X,
  Sparkles
} from "lucide-react";

export interface WorkspaceUser {
  fullName: string;
  email: string;
}

interface DashboardProps {
  user: WorkspaceUser;
 page: "app" | "dashboard" | "analysis" | "history" | "settings";
  onNavigate: (
    page: "dashboard" | "analysis" | "history" | "settings"
  ) => void;
  onLogout: () => void;
  children?: ReactNode;
}

export default function Dashboard({
  user,
  page,
  onNavigate,
  onLogout,
  children
}: DashboardProps) {
  const [profileOpen, setProfileOpen] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);

  const firstLetter =
    user.fullName.trim().charAt(0).toUpperCase() || "U";

  const navigation = [
    {
      label: "Dashboard",
      icon: LayoutDashboard,
      page: "dashboard" as const
    },
    {
      label: "Analyse Request",
      icon: FileSearch,
      page: "analysis" as const
    },
    {
      label: "Analysis History",
      icon: History,
      page: "history" as const
    },
    {
      label: "Settings",
      icon: Settings,
      page: "settings" as const
    }
  ];

  function navigate(
    nextPage: "dashboard" | "analysis" | "history" | "settings"
  ) {
    onNavigate(nextPage);
    setMobileOpen(false);
    setProfileOpen(false);
  }

  return (
    <div className="br-workspace">

      {mobileOpen && (
        <button
          className="br-mobile-overlay"
          aria-label="Close navigation"
          onClick={() => setMobileOpen(false)}
        />
      )}

      {/* SIDEBAR */}
      <aside
        className={`br-sidebar ${
          mobileOpen ? "br-sidebar-open" : ""
        }`}
      >
        <div className="br-sidebar-brand">

          <span className="br-brand-symbol">
            <FileText size={21} />
          </span>

          <span className="br-brand-name">
            BriefReady<span>AI</span>
            <small>WORKSPACE</small>
          </span>

          <button
            className="br-mobile-close"
            onClick={() => setMobileOpen(false)}
            aria-label="Close sidebar"
          >
            <X size={20} />
          </button>

        </div>

        <div className="br-sidebar-section-label">
          WORKSPACE
        </div>

        <nav className="br-sidebar-nav">

          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <button
                key={item.page}
                className={`br-nav-item ${
                  page === item.page ? "br-nav-active" : ""
                }`}
                onClick={() => navigate(item.page)}
              >
                <Icon size={19} />
                <span>{item.label}</span>
              </button>
            );
          })}

        </nav>

        <div className="br-sidebar-bottom">

          <div className="br-sidebar-help">

            <span className="br-help-icon">
              <Sparkles size={18} />
            </span>

            <strong>Plan with clarity</strong>

            <p>
              Turn unclear requests into structured project briefs.
            </p>

          </div>

          <button
            className="br-sidebar-logout"
            onClick={onLogout}
          >
            <LogOut size={18} />
            Log out
          </button>

        </div>
      </aside>

      {/* MAIN AREA */}
      <div className="br-main-area">

        {/* TOP HEADER */}
        <header className="br-topbar">

          <button
            className="br-mobile-menu"
            onClick={() => setMobileOpen(true)}
            aria-label="Open navigation"
          >
            <Menu size={22} />
          </button>

          <div className="br-topbar-title">
            <span>BriefReady AI</span>
            <small>
              / {navigation.find(
                (item) => item.page === page
              )?.label}
            </small>
          </div>

          {/* PROFILE */}
          <div className="br-profile-area">

            <button
              className="br-profile-trigger"
              onClick={() => setProfileOpen(!profileOpen)}
              aria-expanded={profileOpen}
            >
              <span className="br-avatar">
                {firstLetter}
              </span>

              <span className="br-profile-name">
                <strong>{user.fullName}</strong>
                <small>My account</small>
              </span>

              <ChevronDown size={16} />
            </button>

            {profileOpen && (
              <>
                <button
                  className="br-dropdown-dismiss"
                  aria-label="Close profile menu"
                  onClick={() => setProfileOpen(false)}
                />

                <div className="br-profile-dropdown">

                  <div className="br-dropdown-user">

                    <span className="br-avatar">
                      {firstLetter}
                    </span>

                    <div>
                      <strong>{user.fullName}</strong>
                      <small>{user.email}</small>
                    </div>

                  </div>

                  <div className="br-dropdown-divider" />

                  <button
                    onClick={() => navigate("settings")}
                  >
                    <UserRound size={17} />
                    Account settings
                  </button>

                  <button
                    className="br-dropdown-logout"
                    onClick={onLogout}
                  >
                    <LogOut size={17} />
                    Log out
                  </button>

                </div>
              </>
            )}

          </div>

        </header>

        {/* PAGE CONTENT */}
        <main className="br-workspace-content">

          {/* DASHBOARD */}
          {page === "dashboard" && (
            <section className="br-dashboard-page">

              <div className="br-page-heading">

                <div>
                  <span className="br-page-eyebrow">
                    OVERVIEW
                  </span>

                  <h1>
                    Welcome back, {user.fullName.split(" ")[0]}.
                  </h1>

                  <p>
                    Your workspace is ready. What would you like
                    to work on today?
                  </p>
                </div>

                <button
                  className="br-primary-button"
                  onClick={() => navigate("analysis")}
                >
                  <Plus size={18} />
                  New analysis
                </button>

              </div>

              {/* WELCOME SECTION */}
              <div className="br-dashboard-welcome">

                <div className="br-welcome-copy">

                  <span className="br-welcome-label">
                    <Sparkles size={15} />
                    YOUR PROJECT WORKSPACE
                  </span>

                  <h2>
                    Turn unclear requests into clear project plans.
                  </h2>

                  <p>
                    Start with a client request. Identify requirements,
                    discover missing details and prepare a structured brief.
                  </p>

                  <button
                    className="br-welcome-button"
                    onClick={() => navigate("analysis")}
                  >
                    Analyse a request
                    <ArrowRight size={17} />
                  </button>

                </div>

                <div className="br-welcome-illustration">

                  <div className="br-illustration-card">

                    <span>
                      <FileText size={22} />
                    </span>

                    <div>
                      <strong>Project brief</strong>
                      <small>Clear and structured</small>
                    </div>

                    <span className="br-illustration-check">
                      ✓
                    </span>

                  </div>

                  <div className="br-illustration-card br-illustration-card-second">

                    <span>
                      <FileSearch size={22} />
                    </span>

                    <div>
                      <strong>Request analysis</strong>
                      <small>Requirements identified</small>
                    </div>

                    <span className="br-illustration-check">
                      ✓
                    </span>

                  </div>

                </div>

              </div>

              {/* WORKSPACE TOOLS */}
              <div className="br-section-heading">

                <div>
                  <h2>Your workspace</h2>
                  <p>Quick access to your project tools.</p>
                </div>

              </div>

              <div className="br-dashboard-tools">

                <button
                  className="br-tool-card"
                  onClick={() => navigate("analysis")}
                >
                  <span className="br-tool-icon">
                    <FileSearch size={21} />
                  </span>

                  <strong>Analyse a request</strong>

                  <p>
                    Review client requirements and find missing details.
                  </p>

                  <span className="br-tool-link">
                    Start analysis
                    <ArrowRight size={16} />
                  </span>
                </button>

                <button
                  className="br-tool-card"
                  onClick={() => navigate("history")}
                >
                  <span className="br-tool-icon br-tool-icon-blue">
                    <History size={21} />
                  </span>

                  <strong>Analysis history</strong>

                  <p>
                    View your previous analyses when history is connected.
                  </p>

                  <span className="br-tool-link">
                    View history
                    <ArrowRight size={16} />
                  </span>
                </button>

                <button
                  className="br-tool-card"
                  onClick={() => navigate("settings")}
                >
                  <span className="br-tool-icon br-tool-icon-orange">
                    <Settings size={21} />
                  </span>

                  <strong>Account settings</strong>

                  <p>
                    View your current account information.
                  </p>

                  <span className="br-tool-link">
                    Open settings
                    <ArrowRight size={16} />
                  </span>
                </button>

              </div>

            </section>
          )}

          {/* ANALYSIS PAGE */}
          {page === "analysis" && children}

          {/* HISTORY PAGE */}
          {page === "history" && (
            <section className="br-simple-page">

              <span className="br-page-eyebrow">
                YOUR WORK
              </span>

              <h1>Analysis History</h1>

              <p>
                Previously saved project analyses will appear here.
              </p>

              <div className="br-empty-state">

                <span>
                  <History size={27} />
                </span>

                <h2>No analysis history yet</h2>

                <p>
                  Your previous analyses are not stored yet.
                  History will be available after persistence is integrated.
                </p>

                <button
                  className="br-primary-button"
                  onClick={() => navigate("analysis")}
                >
                  <Plus size={17} />
                  Start an analysis
                </button>

              </div>

            </section>
          )}

          {/* SETTINGS PAGE */}
          {page === "settings" && (
            <section className="br-simple-page">

              <span className="br-page-eyebrow">
                PREFERENCES
              </span>

              <h1>Account Settings</h1>

              <p>
                View the account details entered in this frontend preview.
              </p>

              <div className="br-settings-card">

                <div className="br-settings-avatar">
                  {firstLetter}
                </div>

                <div className="br-settings-field">
                  <label>Full name</label>
                  <strong>{user.fullName}</strong>
                </div>

                <div className="br-settings-field">
                  <label>Email address</label>
                  <strong>{user.email}</strong>
                </div>

                <p className="br-settings-note">
                  Account editing and secure authentication will be
                  connected during backend integration.
                </p>

              </div>

            </section>
          )}

        </main>

      </div>

    </div>
  );
}
