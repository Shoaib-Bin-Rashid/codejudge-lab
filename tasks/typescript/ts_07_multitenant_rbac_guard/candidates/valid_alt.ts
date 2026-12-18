import type { Action, Actor, Resource } from "../reference";

export function canAccessResource(actor: Actor, action: Action, resource: Resource): boolean {
  if (actor.suspended || !actor.userId || !actor.tenantId || !resource.tenantId) {
    return false;
  }
  const isMutation = action !== "read";
  if (resource.archived && isMutation) {
    return false;
  }
  switch (actor.role) {
    case "platform_auditor":
      return action === "read";
    case "tenant_admin":
      return actor.tenantId === resource.tenantId;
    case "member":
      return actor.tenantId === resource.tenantId && (action === "read" || actor.userId === resource.ownerId);
    default: {
      const _never: never = actor.role;
      return Boolean(_never) && false;
    }
  }
}
