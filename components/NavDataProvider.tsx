"use client";

import React, { createContext, useContext } from "react";
import type { NavLatestPost } from "./navConfig";

/**
 * Carries the newest blog post from the root layout (server) to the Navbar,
 * so the Resources panel stays current without shipping the blog index to the
 * browser. Many pages render MarketingLayout from client components, so the
 * Navbar can't read blog data directly.
 */
const NavDataContext = createContext<NavLatestPost | null>(null);

export function NavDataProvider({
  latestPost,
  children,
}: {
  latestPost: NavLatestPost | null;
  children: React.ReactNode;
}) {
  return <NavDataContext.Provider value={latestPost}>{children}</NavDataContext.Provider>;
}

export function useNavLatestPost(): NavLatestPost | null {
  return useContext(NavDataContext);
}
