"use client";

import React, { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import Image from "next/image";
import { usePathname } from "next/navigation";
import { ArrowRight, ArrowUpRight, ChevronDown, Menu, X } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import Container from "./Container";
import { buildNavItems, isMenu, type NavFeature, type NavGroup, type NavLink, type NavMenu } from "./navConfig";
import { useNavLatestPost } from "./NavDataProvider";

const CLOSE_DELAY_MS = 160;
const EASE_OUT: [number, number, number, number] = [0.16, 1, 0.3, 1];

export default function Navbar() {
  // Newest published blog post, shown as the Resources panel's feature card.
  const latestPost = useNavLatestPost();
  const items = useMemo(() => buildNavItems(latestPost), [latestPost]);
  const [activeMenu, setActiveMenu] = useState<string | null>(null);
  const [activeGroup, setActiveGroup] = useState(0);
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);
  const [openAccordion, setOpenAccordion] = useState<string | null>(null);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const pathname = usePathname();

  const cancelClose = () => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    closeTimer.current = null;
  };

  const openMenu = (id: string) => {
    cancelClose();
    if (id !== activeMenu) setActiveGroup(0);
    setActiveMenu(id);
  };

  const scheduleClose = () => {
    cancelClose();
    closeTimer.current = setTimeout(() => setActiveMenu(null), CLOSE_DELAY_MS);
  };

  const closeAll = () => {
    cancelClose();
    setActiveMenu(null);
    setIsDrawerOpen(false);
  };

  // Escape closes everything.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setActiveMenu(null);
        setIsDrawerOpen(false);
      }
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, []);

  // Lock page scroll while the mobile menu is open.
  useEffect(() => {
    document.body.style.overflow = isDrawerOpen ? "hidden" : "";
    return () => {
      document.body.style.overflow = "";
    };
  }, [isDrawerOpen]);

  useEffect(() => () => cancelClose(), []);

  const active = items.find((i) => i.id === activeMenu);
  const activePanel = active && isMenu(active) ? active : null;

  return (
    <>
      {/* Dark, blurred backdrop behind the open panel (sits under the sticky header). */}
      <AnimatePresence>
        {activePanel && (
          <motion.div
            key="nav-scrim"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.25 }}
            className="nav-scrim fixed inset-0 z-30 hidden lg:block"
            aria-hidden="true"
            onClick={() => setActiveMenu(null)}
          />
        )}
      </AnimatePresence>

      <header
        className={`sticky top-0 z-40 h-[var(--home-nav-h)] w-full border-b transition-colors duration-200 ${
          activePanel
            ? "border-transparent bg-white"
            : "border-[#ECE5FB] bg-[rgba(251,250,255,0.94)] backdrop-blur-[14px] backdrop-saturate-160 sm:bg-[rgba(251,250,255,0.82)]"
        }`}
        onMouseLeave={scheduleClose}
        onMouseEnter={cancelClose}
      >
        <Container className="h-full">
          <div className="flex h-full items-center gap-6 lg:gap-4 xl:gap-10">
            {/* Logo */}
            <Link prefetch={false} href="/" className="flex shrink-0 items-center" onClick={closeAll}>
              <Image
                src="/images/buyience.png"
                alt="buyience"
                width={160}
                height={38}
                priority
                className="h-[25px] w-auto object-contain sm:h-[26px] lg:h-[32px] xl:h-[36px]"
                style={{ width: "auto" }}
              />
            </Link>

            {/* Desktop links */}
            <nav className="hidden flex-1 items-center justify-center gap-0.5 lg:flex xl:gap-1.5" aria-label="Main navigation">
              {items.map((item) => {
                if (!isMenu(item)) {
                  return (
                    <Link
                      key={item.id}
                      prefetch={false}
                      href={item.href}
                      onMouseEnter={() => setActiveMenu(null)}
                      onClick={closeAll}
                      className={`nav-top-item ${pathname === item.href ? "is-current" : ""}`}
                    >
                      {item.label}
                    </Link>
                  );
                }
                const isOpen = activeMenu === item.id;
                return (
                  <button
                    key={item.id}
                    type="button"
                    className={`nav-top-item ${isOpen ? "is-open" : ""}`}
                    aria-expanded={isOpen}
                    aria-controls="nav-mega-panel"
                    onMouseEnter={() => openMenu(item.id)}
                    onFocus={() => {
                      if (activeMenu) openMenu(item.id);
                    }}
                    onClick={() => (isOpen ? setActiveMenu(null) : openMenu(item.id))}
                  >
                    {item.label}
                    <ChevronDown
                      className={`h-3.5 w-3.5 transition-transform duration-200 ${isOpen ? "rotate-180" : ""}`}
                      aria-hidden="true"
                    />
                  </button>
                );
              })}
            </nav>

            {/* Desktop actions: flat pills, no shadows */}
            <div className="ml-auto hidden shrink-0 items-center gap-2 lg:flex">
              <a href="https://app.buyience.com" className="nav-cta nav-cta-ghost">
                Login
              </a>
              <Link prefetch={false} href="/request-a-demo" className="nav-cta nav-cta-outline !hidden xl:!inline-flex" onClick={closeAll}>
                Request Demo
              </Link>
              <a href="https://app.buyience.com/register" className="nav-cta nav-cta-solid">
                Start free trial
                <span className="nav-cta-arrow" aria-hidden="true">
                  <ArrowRight className="h-3.5 w-3.5" />
                </span>
              </a>
            </div>

            {/* Mobile menu button */}
            <div className="ml-auto flex lg:hidden">
              <button
                type="button"
                className="inline-flex cursor-pointer items-center justify-center rounded-lg p-1.5 text-slate-600 transition-colors hover:bg-slate-50 hover:text-slate-900 sm:rounded-xl sm:p-2.5"
                aria-expanded={isDrawerOpen}
                aria-controls="nav-drawer"
                aria-label="Open menu"
                onClick={() => setIsDrawerOpen(true)}
              >
                <Menu className="h-5 w-5 sm:h-6 sm:w-6" />
              </button>
            </div>
          </div>
        </Container>

        {/* Floating panel. The top padding is a hover bridge across the gap under the header. */}
        <AnimatePresence>
          {activePanel && (
            <motion.div
              key="nav-panel"
              id="nav-mega-panel"
              initial={{ opacity: 0, y: -14, scale: 0.98 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit={{ opacity: 0, y: -10, scale: 0.985, transition: { duration: 0.14 } }}
              transition={{ duration: 0.32, ease: EASE_OUT }}
              style={{ transformOrigin: "top center" }}
              className="absolute inset-x-0 top-full hidden pt-3 lg:block"
            >
              <Container>
                <MegaPanel
                  menu={activePanel}
                  activeGroup={Math.min(activeGroup, activePanel.groups.length - 1)}
                  onGroupChange={setActiveGroup}
                  onNavigate={closeAll}
                />
              </Container>
            </motion.div>
          )}
        </AnimatePresence>
      </header>

      {/* Mobile drawer */}
      <AnimatePresence>
        {isDrawerOpen && (
          <>
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setIsDrawerOpen(false)}
              className="fixed inset-0 z-40 bg-[#1B1033]/45 backdrop-blur-[6px] lg:hidden"
            />
            <motion.div
              id="nav-drawer"
              role="dialog"
              aria-modal="true"
              aria-label="Menu"
              initial={{ x: "100%" }}
              animate={{ x: 0 }}
              exit={{ x: "100%" }}
              transition={{ type: "spring", damping: 26, stiffness: 240 }}
              className="fixed inset-y-0 right-0 z-50 flex w-full max-w-md flex-col overflow-y-auto bg-white shadow-2xl lg:hidden"
            >
              <div className="flex items-center justify-between border-b border-slate-100 px-5 py-4">
                <Link prefetch={false} href="/" className="flex items-center" onClick={closeAll}>
                  <Image
                    src="/images/buyience.png"
                    alt="buyience"
                    width={130}
                    height={30}
                    className="h-7 w-auto object-contain"
                    style={{ width: "auto" }}
                  />
                </Link>
                <button
                  type="button"
                  className="inline-flex cursor-pointer items-center justify-center rounded-xl p-2 text-slate-500 transition-colors hover:bg-slate-50 hover:text-slate-800"
                  onClick={() => setIsDrawerOpen(false)}
                  aria-label="Close menu"
                >
                  <X className="h-6 w-6" />
                </button>
              </div>

              <div className="flex flex-grow flex-col px-5">
                {items.map((item) => {
                  if (!isMenu(item)) {
                    return (
                      <Link
                        key={item.id}
                        prefetch={false}
                        href={item.href}
                        className="block border-b border-slate-100 py-4 text-base font-bold text-slate-800"
                        onClick={closeAll}
                      >
                        {item.label}
                      </Link>
                    );
                  }
                  const open = openAccordion === item.id;
                  return (
                    <div key={item.id} className="border-b border-slate-100">
                      <button
                        type="button"
                        onClick={() => setOpenAccordion(open ? null : item.id)}
                        className="flex w-full cursor-pointer items-center justify-between py-4 text-base font-bold text-slate-800"
                        aria-expanded={open}
                      >
                        {item.label}
                        <ChevronDown
                          className={`h-4.5 w-4.5 text-slate-400 transition-transform ${open ? "rotate-180" : ""}`}
                        />
                      </button>
                      <AnimatePresence initial={false}>
                        {open && (
                          <motion.div
                            initial={{ height: 0, opacity: 0 }}
                            animate={{ height: "auto", opacity: 1 }}
                            exit={{ height: 0, opacity: 0 }}
                            className="overflow-hidden"
                          >
                            <div className="flex flex-col gap-4 pb-5">
                              {item.groups.map((group) => (
                                <div key={group.heading}>
                                  <p className="nav-group-heading mb-1.5">{group.heading}</p>
                                  <div className="flex flex-col">
                                    {group.links.map((link) => (
                                      <NavAnchor
                                        key={link.href + link.title}
                                        link={link}
                                        onNavigate={closeAll}
                                        className="block py-2 text-[15px] font-semibold text-slate-700 hover:text-[#6E2CF4]"
                                      >
                                        {link.title}
                                      </NavAnchor>
                                    ))}
                                    {group.more && (
                                      <Link
                                        prefetch={false}
                                        href={group.more.href}
                                        onClick={closeAll}
                                        className="inline-flex items-center gap-1 py-2 text-sm font-bold text-[#6E2CF4]"
                                      >
                                        {group.more.label}
                                        <ArrowRight className="h-3.5 w-3.5" />
                                      </Link>
                                    )}
                                  </div>
                                </div>
                              ))}
                            </div>
                          </motion.div>
                        )}
                      </AnimatePresence>
                    </div>
                  );
                })}

                <a
                  href="https://app.buyience.com"
                  className="block border-b border-slate-100 py-4 text-base font-bold text-slate-800"
                  onClick={closeAll}
                >
                  Login
                </a>
              </div>

              <div className="flex flex-col gap-3 px-5 pb-6 pt-8">
                <Link
                  prefetch={false}
                  href="/request-a-demo"
                  className="nav-cta nav-cta-outline nav-cta-block"
                  onClick={closeAll}
                >
                  Request Demo
                </Link>
                <a
                  href="https://app.buyience.com/register"
                  className="nav-cta nav-cta-solid nav-cta-block"
                  onClick={closeAll}
                >
                  Start free trial
                  <span className="nav-cta-arrow" aria-hidden="true">
                    <ArrowRight className="h-3.5 w-3.5" />
                  </span>
                </a>
              </div>
            </motion.div>
          </>
        )}
      </AnimatePresence>
    </>
  );
}

function NavAnchor({
  link,
  className,
  onNavigate,
  children,
}: {
  link: NavLink;
  className?: string;
  onNavigate: () => void;
  children: React.ReactNode;
}) {
  if (link.external) {
    return (
      <a href={link.href} className={className} onClick={onNavigate}>
        {children}
      </a>
    );
  }
  return (
    <Link prefetch={false} href={link.href} className={className} onClick={onNavigate}>
      {children}
    </Link>
  );
}

/**
 * Panel = left rail of categories (hover or click to switch), the selected
 * category's links in the middle, and a promo card on the right.
 */
function MegaPanel({
  menu,
  activeGroup,
  onGroupChange,
  onNavigate,
}: {
  menu: NavMenu;
  activeGroup: number;
  onGroupChange: (index: number) => void;
  onNavigate: () => void;
}) {
  const group = menu.groups[activeGroup];
  return (
    <div className="nav-mega grid grid-cols-[220px_minmax(0,1fr)_minmax(300px,380px)] xl:grid-cols-[260px_minmax(0,1fr)_minmax(340px,420px)]">
      {/* Left rail */}
      <nav className="nav-rail" aria-label={`${menu.label} categories`}>
        {menu.groups.map((g, i) => {
          const selected = i === activeGroup;
          const common = {
            className: `nav-rail-item ${selected ? "is-active" : ""}`,
            onMouseEnter: () => onGroupChange(i),
            onFocus: () => onGroupChange(i),
          };
          const content = (
            <>
              {g.heading}
              <ArrowRight className="h-4 w-4 shrink-0" aria-hidden="true" />
            </>
          );
          // Like vanta.com: hover switches the list, click opens the category's page.
          return g.href ? (
            <Link
              key={g.heading}
              prefetch={false}
              href={g.href}
              aria-current={selected ? "true" : undefined}
              onClick={onNavigate}
              {...common}
            >
              {content}
            </Link>
          ) : (
            <button
              key={g.heading}
              type="button"
              aria-pressed={selected}
              onClick={() => onGroupChange(i)}
              {...common}
            >
              {content}
            </button>
          );
        })}
      </nav>

      {/* Selected category's links */}
      <div id={`nav-group-${menu.id}`} aria-live="polite" className="min-w-0 px-8 py-7 xl:px-10">
        <AnimatePresence mode="wait" initial={false}>
          <motion.div
            key={`${menu.id}-${activeGroup}`}
            initial={{ opacity: 0, x: 8 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: -4 }}
            transition={{ duration: 0.16, ease: "easeOut" }}
          >
            <GroupLinks group={group} onNavigate={onNavigate} />
          </motion.div>
        </AnimatePresence>
      </div>

      {/* Promo card */}
      <div className="py-7 pr-7">{menu.feature && <FeatureCard feature={menu.feature} onNavigate={onNavigate} />}</div>
    </div>
  );
}

function GroupLinks({ group, onNavigate }: { group: NavGroup; onNavigate: () => void }) {
  return (
    <>
      <ul className="flex flex-col">
        {group.links.map((link) => (
          <li key={link.href + link.title}>
            <NavAnchor link={link} onNavigate={onNavigate} className="nav-mega-link group">
              <span className="flex items-center gap-1.5 text-[16px] font-bold tracking-[-0.01em] text-[#1B1033] transition-colors group-hover:text-[#6E2CF4]">
                {link.title}
                {link.external ? (
                  <ArrowUpRight className="h-3.5 w-3.5 text-slate-400" aria-hidden="true" />
                ) : (
                  <ArrowRight
                    className="h-3.5 w-3.5 -translate-x-1 opacity-0 transition-all group-hover:translate-x-0 group-hover:opacity-100"
                    aria-hidden="true"
                  />
                )}
              </span>
              {link.description && (
                <span className="mt-1 block text-[13.5px] leading-snug text-[#5A4B7C]">{link.description}</span>
              )}
            </NavAnchor>
          </li>
        ))}
      </ul>
      {group.more && (
        <Link
          prefetch={false}
          href={group.more.href}
          onClick={onNavigate}
          className="mt-3 inline-flex items-center gap-1 px-3 text-[14px] font-bold text-[#6E2CF4] hover:text-[#5B21D8]"
        >
          {group.more.label}
          <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
        </Link>
      )}
    </>
  );
}

function FeatureCard({ feature, onNavigate }: { feature: NavFeature; onNavigate: () => void }) {
  return (
    <Link prefetch={false} href={feature.href} onClick={onNavigate} className="group flex h-full flex-col">
      {feature.image ? (
        <div className="relative aspect-video overflow-hidden rounded-xl border border-[#E8E4F4] bg-[#F4EFFF]">
          <Image
            src={feature.image}
            alt={feature.imageAlt ?? ""}
            fill
            sizes="420px"
            className="object-contain transition-transform duration-500 group-hover:scale-[1.03]"
          />
        </div>
      ) : (
        <div className="nav-promo relative flex aspect-[16/10] flex-col items-center justify-center overflow-hidden rounded-xl px-6 text-center">
          <svg
            className="pointer-events-none absolute inset-0 h-full w-full"
            viewBox="0 0 400 250"
            preserveAspectRatio="none"
            aria-hidden="true"
          >
            <path d="M90 250 C 180 170, 250 70, 400 60 L 400 250 Z" fill="#7C3AED" />
            <path d="M160 250 C 240 190, 300 120, 400 110 L 400 250 Z" fill="#9B5DE5" opacity="0.55" />
          </svg>
          <span className="relative text-[11px] font-bold uppercase tracking-[0.14em] text-white/85">
            {feature.eyebrow}
          </span>
          <span className="relative mt-2.5 text-[22px] font-extrabold leading-[1.2] tracking-[-0.02em] text-white xl:text-[24px]">
            {feature.title}
          </span>
        </div>
      )}
      {feature.image && (
        <>
          <span className="mt-3 text-[11px] font-bold uppercase tracking-[0.1em] text-[#6E2CF4]">{feature.eyebrow}</span>
          <span className="mt-1 line-clamp-2 text-[15px] font-bold leading-snug text-[#1B1033]">{feature.title}</span>
        </>
      )}
      <span className="mt-3 inline-flex items-center gap-1.5 text-[15px] font-bold text-[#6E2CF4]">
        {feature.cta}
        <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-0.5" aria-hidden="true" />
      </span>
    </Link>
  );
}
