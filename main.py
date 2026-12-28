def market_share(label_streams,total_streams):
    return round(100*label_streams/total_streams,2) if total_streams else 0
def share_change(current_pct,previous_pct):
    return round(current_pct-previous_pct,2)
def rank_labels(shares):
    return sorted(shares.items(),key=lambda x:x[1],reverse=True)
if __name__=="__main__":
    s={"UMF":32.5,"Label B":28.0,"Label C":20.0}
    print(market_share(325,1000),share_change(32.5,30.1),rank_labels(s))
