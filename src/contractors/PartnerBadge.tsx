type Props = {
  className?: string;
  /** プレミアム掲載(有料掲載区分)の企業なら true。ラベルをゴールド文字の「PREMIUM PARTNER」にする。 */
  premium?: boolean;
};

/**
 * 親方ドットコム パートナーズ掲載企業を示す共通バッジ。企業カード・個人企業ページなどで再利用する。
 * プレミアムは有料掲載の区分を示すもので、施工品質の認定・保証を表すものではない。
 */
export default function PartnerBadge({ className = "", premium = false }: Props) {
  return (
    <p
      className={`inline-flex items-stretch bg-[#1a1a1a] font-bold text-[13px] leading-none tracking-[0.12em] whitespace-nowrap ${
        premium ? "text-[#E9BF3C]" : "text-white"
      } ${className}`}
    >
      <span className="block w-[6px] bg-[#FFD000]" />
      <span className="px-3 py-[9px]">{premium ? "PREMIUM PARTNER" : "OYAKATA PARTNER"}</span>
    </p>
  );
}
