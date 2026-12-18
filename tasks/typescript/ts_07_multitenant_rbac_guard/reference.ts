export type Role = "member" | "tenant_admin" | "platform_auditor";
export type Action = "read" | "write" | "delete";

export interface Actor {
  readonly userId: string;
  readonly tenantId: string;
  readonly role: Role;
  readonly suspended?: boolean;
}

export interface Resource {
  readonly id: string;
  readonly tenantId: string;
  readonly ownerId: string;
  readonly archived?: boolean;
}

export function canAccessResource(actor: Actor, action: Action, resource: Resource): boolean {
  if (actor.suspended === true) return false;
  if (!actor.userId || !actor.tenantId || !resource.tenantId) return false;

  if (resource.archived === true && (action === "write" || action === "delete")) {
    return false;
  }

  if (actor.role === "platform_auditor") {
    return action === "read";
  }

  if (actor.tenantId !== resource.tenantId) {
    return false;
  }

  if (actor.role === "tenant_admin") {
    return true;
  }

  if (actor.role === "member") {
    if (action === "read") return true;
    return resource.ownerId === actor.userId;
  }

  return false;
}
