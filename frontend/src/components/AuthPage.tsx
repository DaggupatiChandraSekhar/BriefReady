
import { useState, type FormEvent } from "react";
import {
  ArrowLeft,
  ArrowRight,
  FileText,
  Sparkles,
  ShieldCheck,
  Eye,
  EyeOff,
  Mail,
  Lock,
  User,
  CheckCircle2
} from "lucide-react";

interface AuthPageProps {
  onAuthenticated: (user: {
    fullName: string;
    email: string;
  }) => void;
  onBack: () => void;
}


type AuthMode = "signin" | "signup" | "forgot";

export default function AuthPage({
  onAuthenticated,
  onBack
}: AuthPageProps) {
  const [mode, setMode] = useState<AuthMode>("signin");
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);

  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  function changeMode(nextMode: AuthMode) {
    setMode(nextMode);
    setMessage("");
    setError("");
  }

  function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError("");
    setMessage("");

    if (!email.trim()) {
      setError("Please enter your email address.");
      return;
    }

    if (mode === "forgot") {
      setMessage(
        "Password reset will be available after backend integration."
      );
      return;
    }

    if (!password) {
      setError("Please enter your password.");
      return;
    }

    if (mode === "signup") {
      if (!fullName.trim()) {
        setError("Please enter your full name.");
        return;
      }

      if (password.length < 8) {
        setError("Password must contain at least 8 characters.");
        return;
      }

      if (password !== confirmPassword) {
        setError("Passwords do not match.");
        return;
      }
    }

    // Temporary frontend preview.
    // Backend authentication will be connected here later.
    onAuthenticated({
  fullName: fullName.trim() || "My account",
  email: email.trim()
});
  }

  function handleGoogleSignIn() {
    setMessage(
      "Google Sign In will be connected by the backend developer."
    );
    setError("");
  }

  return (
    <main className="auth-page">
      <section className="auth-left-panel">
        <button
          type="button"
          className="auth-back-home"
          onClick={onBack}
        >
          <ArrowLeft size={17} />
          Back to website
        </button>

        <div className="auth-brand">
          <span className="auth-brand-icon">
            <FileText size={25} />
          </span>

          <span>
            BriefReady<span className="auth-brand-ai">AI</span>
            <small>SMARTER PROJECT PLANNING</small>
          </span>
        </div>

        <div className="auth-left-content">
          <div className="auth-label">
            <Sparkles size={16} />
            YOUR PROJECT STARTS HERE
          </div>

          <h1>
            Turn unclear requests into
            <span> clear project briefs.</span>
          </h1>

          <p>
            Understand project requirements, discover missing
            information and make better project decisions with
            BriefReady AI.
          </p>

          <div className="auth-feature-list">
            <div>
              <CheckCircle2 size={19} />
              Understand client requirements
            </div>

            <div>
              <CheckCircle2 size={19} />
              Identify missing information
            </div>

            <div>
              <CheckCircle2 size={19} />
              Create structured project briefs
            </div>
          </div>
        </div>

        <div className="auth-left-footer">
          <ShieldCheck size={17} />
          A clearer way to plan your projects.
        </div>
      </section>

      <section className="auth-right-panel">
        <div className="auth-form-container">
          <div className="auth-mobile-brand">
            <span className="auth-brand-icon">
              <FileText size={22} />
            </span>
            <strong>
              BriefReady<span className="auth-brand-ai">AI</span>
            </strong>
          </div>

          <div className="auth-form-heading">
            <span className="auth-form-eyebrow">
              {mode === "signup"
                ? "GET STARTED"
                : mode === "forgot"
                ? "ACCOUNT RECOVERY"
                : "WELCOME BACK"}
            </span>

            <h2>
              {mode === "signup"
                ? "Create your account"
                : mode === "forgot"
                ? "Reset your password"
                : "Sign in to BriefReady"}
            </h2>

            <p>
              {mode === "signup"
                ? "Create an account to start your workspace."
                : mode === "forgot"
                ? "Enter your email address to recover your account."
                : "Enter your details to access your workspace."}
            </p>
          </div>

          {mode !== "forgot" && (
            <>
              <button
                type="button"
                className="auth-google-button"
                onClick={handleGoogleSignIn}
              >
                <span className="auth-google-icon">G</span>
                Continue with Google
              </button>

              <div className="auth-divider">
                <span />
                <small>OR CONTINUE WITH EMAIL</small>
                <span />
              </div>
            </>
          )}

          <form className="auth-form" onSubmit={handleSubmit}>
            {mode === "signup" && (
              <div className="auth-field">
                <label htmlFor="auth-name">Full Name</label>

                <div className="auth-input-wrap">
                  <User size={18} />
                  <input
                    id="auth-name"
                    type="text"
                    placeholder="Enter your full name"
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                    autoComplete="name"
                    required
                  />
                </div>
              </div>
            )}

            <div className="auth-field">
              <label htmlFor="auth-email">Email Address</label>

              <div className="auth-input-wrap">
                <Mail size={18} />
                <input
                  id="auth-email"
                  type="email"
                  placeholder="you@example.com"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  autoComplete="email"
                  required
                />
              </div>
            </div>

            {mode !== "forgot" && (
              <div className="auth-field">
                <div className="auth-label-row">
                  <label htmlFor="auth-password">Password</label>

                  {mode === "signin" && (
                    <button
                      type="button"
                      className="auth-text-button"
                      onClick={() => changeMode("forgot")}
                    >
                      Forgot password?
                    </button>
                  )}
                </div>

                <div className="auth-input-wrap">
                  <Lock size={18} />

                  <input
                    id="auth-password"
                    type={showPassword ? "text" : "password"}
                    placeholder="Enter your password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    autoComplete={
                      mode === "signup"
                        ? "new-password"
                        : "current-password"
                    }
                    required
                  />

                  <button
                    type="button"
                    className="auth-eye-button"
                    onClick={() => setShowPassword(!showPassword)}
                    aria-label={
                      showPassword ? "Hide password" : "Show password"
                    }
                  >
                    {showPassword ? (
                      <EyeOff size={18} />
                    ) : (
                      <Eye size={18} />
                    )}
                  </button>
                </div>
              </div>
            )}

            {mode === "signup" && (
              <div className="auth-field">
                <label htmlFor="auth-confirm-password">
                  Confirm Password
                </label>

                <div className="auth-input-wrap">
                  <Lock size={18} />

                  <input
                    id="auth-confirm-password"
                    type={showConfirmPassword ? "text" : "password"}
                    placeholder="Confirm your password"
                    value={confirmPassword}
                    onChange={(e) => setConfirmPassword(e.target.value)}
                    autoComplete="new-password"
                    required
                  />

                  <button
                    type="button"
                    className="auth-eye-button"
                    onClick={() =>
                      setShowConfirmPassword(!showConfirmPassword)
                    }
                    aria-label={
                      showConfirmPassword
                        ? "Hide password"
                        : "Show password"
                    }
                  >
                    {showConfirmPassword ? (
                      <EyeOff size={18} />
                    ) : (
                      <Eye size={18} />
                    )}
                  </button>
                </div>
              </div>
            )}

            {error && (
              <div className="auth-error" role="alert">
                {error}
              </div>
            )}

            {message && (
              <div className="auth-info" role="status">
                {message}
              </div>
            )}

            <button type="submit" className="auth-submit-button">
              {mode === "signup"
                ? "Create Account"
                : mode === "forgot"
                ? "Continue"
                : "Sign In"}

              <ArrowRight size={18} />
            </button>
          </form>

          <div className="auth-switch">
            {mode === "signup" ? (
              <>
                Already have an account?{" "}
                <button onClick={() => changeMode("signin")}>
                  Sign In
                </button>
              </>
            ) : mode === "forgot" ? (
              <>
                Remember your password?{" "}
                <button onClick={() => changeMode("signin")}>
                  Back to Sign In
                </button>
              </>
            ) : (
              <>
                Don't have an account?{" "}
                <button onClick={() => changeMode("signup")}>
                  Create Account
                </button>
              </>
            )}
          </div>

          <p className="auth-terms">
            By continuing, you agree to our Terms of Service
            and Privacy Policy.
          </p>
        </div>
      </section>
    </main>
  );
}
