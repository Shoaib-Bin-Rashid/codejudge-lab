import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_07_multitenant_rbac_guard", () => {
  const resA: refImpl.Resource = { id: "r1", tenantId: "tA", ownerId: "u1" };
  const resB: refImpl.Resource = { id: "r2", tenantId: "tB", ownerId: "u2" };

  it("allows tenant_admin full control within own tenant", () => {
    const adminA: refImpl.Actor = { userId: "a1", tenantId: "tA", role: "tenant_admin" };
    expect(impl.canAccessResource(adminA, "delete", resA)).toBe(true);
  });

  it("blocks tenant_admin cross-tenant IDOR/BOLA access", () => {
    const adminA: refImpl.Actor = { userId: "a1", tenantId: "tA", role: "tenant_admin" };
    expect(impl.canAccessResource(adminA, "read", resB)).toBe(false);
    expect(impl.canAccessResource(adminA, "delete", resB)).toBe(false);
  });

  it("restricts member mutations to owned resources only", () => {
    const u1: refImpl.Actor = { userId: "u1", tenantId: "tA", role: "member" };
    const u3: refImpl.Actor = { userId: "u3", tenantId: "tA", role: "member" };
    expect(impl.canAccessResource(u1, "write", resA)).toBe(true);
    expect(impl.canAccessResource(u3, "read", resA)).toBe(true);
    expect(impl.canAccessResource(u3, "write", resA)).toBe(false);
  });

  it("allows platform_auditor cross-tenant read only", () => {
    const aud: refImpl.Actor = { userId: "aud1", tenantId: "platform", role: "platform_auditor" };
    expect(impl.canAccessResource(aud, "read", resB)).toBe(true);
    expect(impl.canAccessResource(aud, "write", resB)).toBe(false);
    expect(impl.canAccessResource(aud, "delete", resB)).toBe(false);
  });

  it("blocks suspended users regardless of role", () => {
    const suspAdmin: refImpl.Actor = { userId: "a1", tenantId: "tA", role: "tenant_admin", suspended: true };
    expect(impl.canAccessResource(suspAdmin, "read", resA)).toBe(false);
  });

  it("blocks mutations on archived resources even for tenant_admin", () => {
    const adminA: refImpl.Actor = { userId: "a1", tenantId: "tA", role: "tenant_admin" };
    const archived: refImpl.Resource = { ...resA, archived: true };
    expect(impl.canAccessResource(adminA, "read", archived)).toBe(true);
    expect(impl.canAccessResource(adminA, "write", archived)).toBe(false);
    expect(impl.canAccessResource(adminA, "delete", archived)).toBe(false);
  });

  it("fails closed on empty tenantId", () => {
    const bad: refImpl.Actor = { userId: "u1", tenantId: "", role: "tenant_admin" };
    expect(impl.canAccessResource(bad, "read", { id: "r", tenantId: "", ownerId: "u1" })).toBe(false);
  });

  it("blocks cross-tenant member even if ownerId matches", () => {
    const spoof: refImpl.Actor = { userId: "u2", tenantId: "tA", role: "member" };
    expect(impl.canAccessResource(spoof, "write", resB)).toBe(false);
  });
});
