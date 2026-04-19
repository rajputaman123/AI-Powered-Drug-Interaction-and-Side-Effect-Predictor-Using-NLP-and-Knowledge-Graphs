import React, { useEffect, useRef } from 'react';

interface Props {
  graphData: {
    nodes: Array<{ id: string; label: string; type: string; class: string; color: string }>;
    edges: Array<{ source: string; target: string; severity: string; description: string; color: string }>;
  };
}

const KnowledgeGraph: React.FC<Props> = ({ graphData }) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const animRef = useRef<number>(0);
  const nodesRef = useRef<any[]>([]);
  const tooltipRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!canvasRef.current || !graphData) return;
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d')!;
    const W = canvas.width;
    const H = canvas.height;

    // Position nodes in a circle
    const n = graphData.nodes.length;
    const cx = W / 2, cy = H / 2;
    const radius = Math.min(W, H) * 0.35;

    nodesRef.current = graphData.nodes.map((node, i) => ({
      ...node,
      x: cx + radius * Math.cos((2 * Math.PI * i) / n - Math.PI / 2),
      y: cy + radius * Math.sin((2 * Math.PI * i) / n - Math.PI / 2),
      vx: 0, vy: 0,
      r: 30,
    }));

    let hoveredNode: any = null;
    let hoveredEdge: any = null;
    let dragNode: any = null;
    let isDragging = false;

    const getNodeAt = (mx: number, my: number) => {
      return nodesRef.current.find(n => Math.hypot(n.x - mx, n.y - my) < n.r + 5);
    };

    const getEdgeAt = (mx: number, my: number) => {
      return graphData.edges.find(e => {
        const src = nodesRef.current.find(n => n.id === e.source);
        const tgt = nodesRef.current.find(n => n.id === e.target);
        if (!src || !tgt) return false;
        const dx = tgt.x - src.x, dy = tgt.y - src.y;
        const len = Math.hypot(dx, dy);
        const t = ((mx - src.x) * dx + (my - src.y) * dy) / (len * len);
        if (t < 0 || t > 1) return false;
        const px = src.x + t * dx, py = src.y + t * dy;
        return Math.hypot(mx - px, my - py) < 10;
      });
    };

    const draw = () => {
      ctx.clearRect(0, 0, W, H);

      // Draw edges
      graphData.edges.forEach(edge => {
        const src = nodesRef.current.find(n => n.id === edge.source);
        const tgt = nodesRef.current.find(n => n.id === edge.target);
        if (!src || !tgt) return;
        const isHovered = hoveredEdge === edge;

        ctx.beginPath();
        ctx.moveTo(src.x, src.y);
        ctx.lineTo(tgt.x, tgt.y);
        ctx.strokeStyle = isHovered ? '#ffffff' : edge.color;
        ctx.lineWidth = isHovered ? 4 : edge.severity === 'none' ? 1.5 : 3;
        ctx.setLineDash(edge.severity === 'none' ? [6, 4] : []);
        ctx.globalAlpha = isHovered ? 1 : 0.75;
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.globalAlpha = 1;

        // Edge label (midpoint)
        if (edge.severity !== 'none') {
          const mx2 = (src.x + tgt.x) / 2;
          const my2 = (src.y + tgt.y) / 2;
          ctx.fillStyle = edge.color;
          ctx.font = 'bold 11px monospace';
          ctx.textAlign = 'center';
          ctx.fillText(edge.severity.toUpperCase(), mx2, my2 - 8);
        }
      });

      // Draw nodes
      nodesRef.current.forEach(node => {
        const isHovered = hoveredNode === node;
        // Glow
        if (isHovered) {
          ctx.shadowColor = node.color;
          ctx.shadowBlur = 20;
        }
        // Circle
        ctx.beginPath();
        ctx.arc(node.x, node.y, isHovered ? node.r + 5 : node.r, 0, Math.PI * 2);
        ctx.fillStyle = node.color + '33';
        ctx.fill();
        ctx.strokeStyle = node.color;
        ctx.lineWidth = isHovered ? 3 : 2;
        ctx.stroke();
        ctx.shadowBlur = 0;

        // Label
        ctx.fillStyle = '#e2e8f0';
        ctx.font = `bold ${isHovered ? 13 : 12}px 'Segoe UI', sans-serif`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        const words = node.label.split(' ');
        if (words.length > 1) {
          ctx.fillText(words[0], node.x, node.y - 7);
          ctx.fillText(words.slice(1).join(' '), node.x, node.y + 7);
        } else {
          ctx.fillText(node.label, node.x, node.y);
        }

        // Class label below
        ctx.fillStyle = node.color;
        ctx.font = '10px monospace';
        ctx.fillText(node.class || '', node.x, node.y + node.r + 14);
      });
    };

    const animate = () => {
      draw();
      animRef.current = requestAnimationFrame(animate);
    };
    animate();

    // Mouse events
    const getPos = (e: MouseEvent) => {
      const rect = canvas.getBoundingClientRect();
      return { x: e.clientX - rect.left, y: e.clientY - rect.top };
    };

    canvas.onmousemove = (e) => {
      const { x, y } = getPos(e);
      if (isDragging && dragNode) {
        dragNode.x = x;
        dragNode.y = y;
        return;
      }
      const prevHovered = hoveredNode;
      hoveredNode = getNodeAt(x, y);
      hoveredEdge = hoveredNode ? null : getEdgeAt(x, y);
      canvas.style.cursor = hoveredNode ? 'grab' : hoveredEdge ? 'pointer' : 'default';

      if (tooltipRef.current) {
        if (hoveredEdge) {
          tooltipRef.current.style.display = 'block';
          tooltipRef.current.style.left = `${e.clientX - canvas.getBoundingClientRect().left + 10}px`;
          tooltipRef.current.style.top = `${e.clientY - canvas.getBoundingClientRect().top + 10}px`;
          tooltipRef.current.innerHTML = `<strong>${hoveredEdge.source} ↔ ${hoveredEdge.target}</strong><br/>${hoveredEdge.description}`;
        } else {
          tooltipRef.current.style.display = 'none';
        }
      }
    };

    canvas.onmousedown = (e) => {
      const { x, y } = getPos(e);
      dragNode = getNodeAt(x, y);
      if (dragNode) { isDragging = true; canvas.style.cursor = 'grabbing'; }
    };

    canvas.onmouseup = () => {
      isDragging = false;
      dragNode = null;
      canvas.style.cursor = 'default';
    };

    canvas.onmouseleave = () => {
      hoveredNode = null;
      hoveredEdge = null;
      if (tooltipRef.current) tooltipRef.current.style.display = 'none';
    };

    return () => {
      cancelAnimationFrame(animRef.current);
      canvas.onmousemove = null;
      canvas.onmousedown = null;
      canvas.onmouseup = null;
      canvas.onmouseleave = null;
    };
  }, [graphData]);

  const severityColors: Record<string, string> = {
    major: '#dc2626',
    moderate: '#f59e0b',
    minor: '#22c55e',
    none: '#6b7280',
    contraindicated: '#7f1d1d',
  };

  return (
    <div className="knowledge-graph">
      <h3>🕸️ Drug Interaction Knowledge Graph</h3>
      <p className="graph-hint">Drag nodes to rearrange • Hover edges for details</p>
      <div className="canvas-container">
        <canvas ref={canvasRef} width={700} height={450} className="graph-canvas" />
        <div ref={tooltipRef} className="graph-tooltip" style={{ display: 'none' }} />
      </div>
      <div className="graph-legend">
        <span className="legend-title">Edge Severity:</span>
        {Object.entries(severityColors).map(([sev, color]) => (
          <span key={sev} className="legend-item">
            <span className="legend-line" style={{ background: color }} />
            {sev}
          </span>
        ))}
      </div>
    </div>
  );
};

export default KnowledgeGraph;
