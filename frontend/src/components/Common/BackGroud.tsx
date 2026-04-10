import { Link } from "@tanstack/react-router"

import { useTheme } from "@/components/theme-provider"
import { cn } from "@/lib/utils"
import backgroundLight from "/assets/images/backgroud-light.png"
import backgroundDark from "/assets/images/backgroud-dark.png"

interface BackGroudProps {
  variant?: "light" | "dark" | "auto"
  className?: string
  children?: React.ReactNode
  asLink?: boolean
}

export function BackGroud({
  variant = "auto",
  className,
  children,
  asLink = false,
}: BackGroudProps) {
  const { resolvedTheme } = useTheme()
  const isDark = resolvedTheme === "dark"

  // 根据变体和主题选择背景图
  const getBackgroundImage = () => {
    if (variant === "light") {
      return `url('${backgroundLight}')`
    } else if (variant === "dark") {
      return `url('${backgroundDark}')`
    } else {
      // auto 模式下根据主题选择
      return isDark ? `url('${backgroundDark}')` : `url('${backgroundLight}')`
    }
  }

  const content = (
    <div
      className={cn(
        "w-full h-full bg-cover bg-center",
        className
      )}
      style={{
        backgroundImage: getBackgroundImage(),
      }}
    >
      {children}
    </div>
  )

  if (!asLink) {
    return content
  }

  return <Link to="/">{content}</Link>
}

export default BackGroud