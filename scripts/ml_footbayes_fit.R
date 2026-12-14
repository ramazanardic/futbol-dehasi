# Real footBayes MCMC, isolated CPU job.
args <- commandArgs(trailingOnly=TRUE)
work <- args[[1]]
library(footBayes)
library(posterior)
d <- read.csv(file.path(work,"input.csv"))
n <- sum(d$is_test)
stopifnot(n >= 50, all(tail(d$is_test,n)==1), all(head(d$is_test,nrow(d)-n)==0))
d$is_test <- NULL
fit <- stan_foot(data=d,model="biv_pois",predict=n,chains=4,parallel_chains=2,
                 iter_warmup=500,iter_sampling=500,seed=42,adapt_delta=.95)
draws <- posterior::draws_of(posterior::as_draws_rvars(fit$fit$draws("y_prev"))$y_prev)
stopifnot(length(dim(draws))==3,dim(draws)[2]==n,dim(draws)[3]==2)
out <- do.call(rbind,lapply(seq_len(n),function(i) data.frame(
  fixture_id=i,home_goals=draws[,i,1],away_goals=draws[,i,2])))
write.csv(out,file.path(work,"draws.csv"),row.names=FALSE)
s <- fit$fit$summary()
ds <- fit$fit$diagnostic_summary()
# Ignore generated predictions in parameter convergence summary.
s <- s[!grepl("^(y_rep|y_prev|log_lik|diff_y|lp__)",s$variable),]
diag <- list(package=as.character(packageVersion("footBayes")),cmdstan=as.character(cmdstanr::cmdstan_version()),
             draws=dim(draws)[1],max_rhat=max(s$rhat,na.rm=TRUE),
             min_ess_bulk=min(s$ess_bulk,na.rm=TRUE),divergences=sum(ds$num_divergent),
             max_treedepth=sum(ds$num_max_treedepth))
jsonlite::write_json(diag,file.path(work,"diagnostics.json"),auto_unbox=TRUE,pretty=TRUE)
writeLines(capture.output(sessionInfo()),file.path(work,"r-environment.txt"))
# Fail closed if the sampler is not adequate for a first comparison.
stopifnot(is.finite(diag$max_rhat),diag$max_rhat<=1.05,diag$min_ess_bulk>=100,
          diag$divergences==0,diag$max_treedepth==0)
