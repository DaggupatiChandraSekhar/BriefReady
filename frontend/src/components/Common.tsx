
export function LoadingMessage() {
  return (
    <div className="loading-message" role="status">
      Analysing your project request...
    </div>
  );
}

export function EmptyMessage({
  message
}: {
  message: string;
}) {
  return (
    <div className="empty-message">
      {message}
    </div>
  );
}
