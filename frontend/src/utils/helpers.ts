
export async function copyToClipboard(text: string) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    return false;
  }
}

export function formatBrief(brief: {
  projectOverview: string;
  objectives: string[];
  deliverables: string[];
  constraints: string[];
  deadline: string | null;
  responsibilities: string[];
  acceptanceCriteria: string[];
}) {
  const section = (
    title: string,
    values: string[]
  ) => `${title}\n${values.length ? values.join("\n") : "To be confirmed"}`;

  return [
    "PROJECT BRIEF",
    "",
    "Project Overview",
    brief.projectOverview || "To be confirmed",
    "",
    section("Objectives", brief.objectives),
    "",
    section("Deliverables", brief.deliverables),
    "",
    section("Constraints", brief.constraints),
    "",
    `Deadline\n${brief.deadline || "To be confirmed"}`,
    "",
    section("Responsibilities", brief.responsibilities),
    "",
    section("Acceptance Criteria", brief.acceptanceCriteria)
  ].join("\n");
}
