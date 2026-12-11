# Accessibility

The dashboard aims to provide readable, keyboard-accessible aggregate research results. The implementation includes a skip link, semantic landmarks, heading structure, keyboard-operable metric buttons, visible focus, pressed states, status announcements, data tables accompanying charts, and reduced-motion CSS.

## Verification checklist

Check keyboard-only navigation, focus order, visible focus, meaningful link names, metric selection announcements, table header associations, text zoom to 200%, narrow viewport behavior, contrast, and reduced-motion preferences. Charts must not rely on color alone; numeric labels and corresponding tables must remain available.

Horizontally scrollable tables are intentional on small screens. Verify that the surrounding page does not overflow. Test with screen readers in addition to automated checks. The current implementation has not been independently audited against WCAG and does not claim conformance.

Report barriers with browser, viewport, assistive technology and steps to reproduce. Avoid including private survey material.
