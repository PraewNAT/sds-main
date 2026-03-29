import math

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def srgb_to_lin(c):
    c = c / 255.0
    if c <= 0.04045:
        return c / 12.92
    else:
        return math.pow((c + 0.055) / 1.055, 2.4)

def lin_to_srgb(c):
    if c <= 0.0031308:
        v = c * 12.92
    else:
        v = 1.055 * math.pow(c, 1/2.4) - 0.055
    return min(max(int(round(v * 255)), 0), 255)

def luminance(r, g, b):
    # sRGB to linear
    lr = srgb_to_lin(r)
    lg = srgb_to_lin(g)
    lb = srgb_to_lin(b)
    # relative luminance
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb

grays = ['#f5f5f5', '#e6e6e6', '#d9d9d9', '#b3b3b3', '#757575', '#444444', '#383838', '#2c2c2c', '#1e1e1e', '#111111']

targets = []
for i, g in enumerate(grays):
    r,g_c,b = hex_to_rgb(g)
    Y = luminance(r, g_c, b)
    targets.append(Y)

def hsl_to_rgb(h, s, l):
    c = (1 - abs(2 * l - 1)) * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = l - c / 2
    r_prime, g_prime, b_prime = 0, 0, 0
    if 0 <= h < 60:
        r_prime, g_prime, b_prime = c, x, 0
    elif 60 <= h < 120:
        r_prime, g_prime, b_prime = x, c, 0
    elif 120 <= h < 180:
        r_prime, g_prime, b_prime = 0, c, x
    elif 180 <= h < 240:
        r_prime, g_prime, b_prime = 0, x, c
    elif 240 <= h < 300:
        r_prime, g_prime, b_prime = x, 0, c
    elif 300 <= h < 360:
        r_prime, g_prime, b_prime = c, 0, x
    return (r_prime + m) * 255, (g_prime + m) * 255, (b_prime + m) * 255

def find_orange_with_luminance(target_Y):
    # Hue 30 is a good orange.
    H = 30
    S = 0.95 
    
    # Binary search for Lightness to match target luminance
    low_L, high_L = 0.0, 1.0
    for _ in range(50):
        mid_L = (low_L + high_L) / 2
        r, g, b = hsl_to_rgb(H, S, mid_L)
        Y = luminance(r, g, b)
        if Y < target_Y:
            low_L = mid_L
        else:
            high_L = mid_L
    
    # Extract final RGB
    r, g, b = hsl_to_rgb(H, S, (low_L+high_L)/2)
    return int(round(r)), int(round(g)), int(round(b))

print("New Orange Colors (matching luminance):")
for i, target_Y in enumerate(targets):
    r, g, b = find_orange_with_luminance(target_Y)
    hx = f"#{r:02x}{g:02x}{b:02x}"
    print(f"{(i+1)*100}: {hx}")
