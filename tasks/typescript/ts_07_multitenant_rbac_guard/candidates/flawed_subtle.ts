import type { Action, Actor, Resource } from "../reference";

export function canAccessResource(actor: Actor, action: Action, resource: Resource): boolean {
  // Classic multi-tenant BOLA/IDOR vulnerability:
  // 1. Short-circuits `if (actor.role === "tenant_admin") return true` BEFORE checking tenantId or archived!
  // 2. Forgets to block suspended accounts!
  if (actor.role === "tenant_admin") return true;
  if (actor.role === "platform_auditor") return action === "read";
  if (actor.tenantId !== resource.tenantId) return false;
  if (action === "read") return true;
  return actor.userId === resource.ownerId;
}
