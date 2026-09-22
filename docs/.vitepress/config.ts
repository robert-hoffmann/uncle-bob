export default {
  title: "Uncle Bob",
  description: "Compact engineering skills with selective loading and meaningful verification.",
  base: "/uncle-bob/",
  outDir: "../dist",
  srcExclude: [
    "AGENTS.md"
  ],
  head: [
    [
      "link",
      {
        rel: "icon",
        type: "image/png",
        href: "/uncle-bob/brand/uncle-bob.png"
      }
    ]
  ],
  themeConfig: {
    nav: [
      {
        text: "Install",
        link: "/install"
      },
      {
        text: "Concepts",
        link: "/guide/skill-system"
      },
      {
        text: "Skills",
        link: "/skills/"
      }
    ],
    sidebar: [
      {
        text: "Start",
        items: [
          {
            text: "Overview",
            link: "/"
          },
          {
            text: "Install and update",
            link: "/install"
          }
        ]
      },
      {
        text: "Concepts",
        items: [
          {
            text: "How the skills work",
            link: "/guide/skill-system"
          },
          {
            text: "Engineering guidance",
            link: "/guide/core-stack"
          },
          {
            text: "Choose guidance by the problem",
            link: "/guide/routing-model"
          },
          {
            text: "Load relevant detail",
            link: "/guide/references-progressive-disclosure"
          },
          {
            text: "Portable payload and host boundaries",
            link: "/guide/portability-model"
          }
        ]
      },
      {
        text: "Skills",
        items: [
          {
            text: "Catalog",
            link: "/skills/"
          },
          {
            text: "ub-quality",
            link: "/skills/ub-quality"
          },
          {
            text: "ub-authoring",
            link: "/skills/ub-authoring"
          },
          {
            text: "ub-customizations",
            link: "/skills/ub-customizations"
          },
          {
            text: "ub-python",
            link: "/skills/ub-python"
          },
          {
            text: "ub-ts",
            link: "/skills/ub-ts"
          },
          {
            text: "ub-css",
            link: "/skills/ub-css"
          },
          {
            text: "ub-vuejs",
            link: "/skills/ub-vuejs"
          },
          {
            text: "ub-nuxt",
            link: "/skills/ub-nuxt"
          },
          {
            text: "ub-tailwind",
            link: "/skills/ub-tailwind"
          }
        ]
      }
    ],
    socialLinks: [
      {
        icon: "github",
        link: "https://github.com/robert-hoffmann/uncle-bob"
      }
    ],
    search: {
      provider: "local"
    },
    editLink: {
      pattern: "https://github.com/robert-hoffmann/uncle-bob/edit/main/docs/:path",
      text: "Edit this page on GitHub"
    },
    footer: {
      message: "Uncle Bob skill documentation",
      copyright: "\u00a9 2026 Robert Hoffmann"
    }
  }
};
