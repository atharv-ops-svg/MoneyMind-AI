
export default function LoadingScreen() {
  return (
    <div className="moneymind-loading">
      <div className="moneymind-loading-content">
        <img
          src={`${import.meta.env.BASE_URL}logo.png`}
          alt="MoneyMind AI"
          className="moneymind-loading-logo"
        />

        <h1>MoneyMind AI</h1>

        <p className="moneymind-loading-tagline">
          Your finances. Your clarity.
        </p>

        <div
          className="moneymind-loading-track"
          role="progressbar"
          aria-label="Loading"
        >
          <div className="moneymind-loading-progress" />
        </div>

        <p className="moneymind-loading-status">
          Preparing your workspace...
        </p>
      </div>
    </div>
  )
}
