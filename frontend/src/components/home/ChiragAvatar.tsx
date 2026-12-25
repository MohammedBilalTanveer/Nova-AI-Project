/** Chirag as he looks in the worlds (round white head, dark visor, cyan eyes), drawn flat so the home page needs no 3D. */
import { tokens } from "../../tokens";

export function ChiragAvatar({ size = 48, active = false }: { size?: number; active?: boolean }) {
  return (
    <svg width={size} height={size} viewBox="0 0 48 48" aria-hidden focusable="false" className="shrink-0">
      <line x1="24" y1="4" x2="24" y2="11" stroke={tokens.colors.chiragAntenna} strokeWidth="2" />
      <circle cx="24" cy="4" r="3" fill={tokens.colors.chiragBeacon} className={active ? "anim-glow" : ""} />
      <circle cx="24" cy="26" r="17" fill={tokens.colors.chiragShell} />
      <path d="M9 33a17 17 0 0 0 30 0c-4 4-26 4-30 0Z" fill={tokens.colors.chiragAccent} opacity="0.75" />
      <rect x="11" y="18" width="26" height="13" rx="6.5" fill={tokens.colors.chiragVisor} />
      <circle cx="19" cy="24.5" r="2.4" fill={tokens.colors.chiragEye} className={active ? "anim-glow" : ""} />
      <circle cx="29" cy="24.5" r="2.4" fill={tokens.colors.chiragEye} className={active ? "anim-glow" : ""} />
      <rect x="17" y="44" width="14" height="3" rx="1.5" fill={tokens.colors.chiragAccent} />
    </svg>
  );
}
